"""TRIA alternative mechanism S1: definitions only. No tensor import/construction at import.
V03 full-prefix path; reuse A parameters and equations. S2/S3 execution not admitted.
"""
import hashlib
from src.tria_stage0.graphs import common, attention
from src.tria_stage0.measurement import path_primitives as pp

D, HEADS, WIDTH, RANK, MLP = 112, 4, 28, 32, 273
SEEDS = (1729, 203)
PARAMETERS = {"M0": 1038465, "M1": 1038480}

def head_seed(seed, architecture):
    digest = hashlib.sha256(f"TRIA-V03-HEAD|{seed}|{architecture}".encode("ascii")).digest()
    return int.from_bytes(digest[:8], "big") % (2**63)

def make_candidate(torch, architecture, seed):
    """Definition for separately admitted future execution only.
    The common source is reused, not modified. No construction in S1 audit.
    """
    if architecture not in PARAMETERS or type(seed) is not int or seed not in SEEDS:
        raise ValueError("candidate identity")
    nn = torch.nn
    # The common A initializer has the same draw sequence for both candidates.
    with torch.random.fork_rng(devices=[]):
        torch.manual_seed(seed)
        base = common.make_model(torch, attention.make_block, architecture="A",
                                 checkpoint_id="TRIA-V03-scratch")
    last = base.blocks[-1]
    del last.ff1, last.ff2, last.ln2

    class Candidate(nn.Module):
        def __init__(self):
            super().__init__()
            self.tokens, self.positions, self.kinds = base.tokens, base.positions, base.kinds
            self.patch = base.patch  # inherited capacity, not in text path
            self.blocks, self.final_ln, self.output = base.blocks, base.final_ln, base.output
            self.architecture = architecture
            with torch.random.fork_rng(devices=[]):
                torch.manual_seed(head_seed(seed, architecture))
                if architecture == "M0":
                    self.dense1, self.dense2 = nn.Linear(D, MLP), nn.Linear(MLP, D)
                    added = (self.dense1, self.dense2)
                else:
                    self.role_queries = nn.Parameter(torch.empty(2, D))
                    nn.init.xavier_uniform_(self.role_queries)
                    self.key, self.value = nn.Linear(D,D), nn.Linear(D,D)
                    self.u, self.v = nn.Linear(D,RANK), nn.Linear(D,RANK)
                    self.combine = nn.Linear(2*D+RANK,D)
                    added = (self.key,self.value,self.u,self.v,self.combine)
                for layer in added:
                    nn.init.xavier_uniform_(layer.weight)
                    nn.init.zeros_(layer.bias)
            self.to(device="cpu", dtype=torch.float32)
            if sum(p.numel() for p in self.parameters()) != PARAMETERS[architecture]:
                raise ValueError("parameter count mismatch")

        def forward(self, token_ids):
            """Final-position logits [B,512]; B=1..16, n=11 or 12.
            All earlier positions use shared causal backbone, no head feedback.
            Future only, no calls from no-model fixtures.
            """
            if token_ids.device.type != "cpu" or token_ids.dtype != torch.long or token_ids.ndim != 2:
                raise ValueError("token tensor contract")
            b,n = token_ids.shape
            if not 1 <= b <= 16 or n not in (11,12):
                raise ValueError("prefix shape")
            if bool(((token_ids < 0) | (token_ids >= 512)).any()):
                raise ValueError("token range")
            if bool((token_ids[:,0] != 1).any()) or bool((token_ids[:,10] != 9).any()):
                raise ValueError("BOS/QUERY")
            if n == 12 and bool(((token_ids[:,11] != 128) & (token_ids[:,11] != 129)).any()):
                raise ValueError("native continuation token")
            pos = torch.arange(n,device=token_ids.device)
            # Same kinds in both arms, independent of label and split.
            kinds = torch.tensor([3,0,0,0,0,0,0,0,0,0,3] + ([3] if n == 12 else []),
                                 dtype=torch.long,device=token_ids.device)
            x = self.tokens(token_ids) + self.positions(pos)[None,:,:] + self.kinds(kinds)[None,:,:]
            mask = torch.ones((n,n),dtype=torch.bool,device=token_ids.device).tril()
            for i,block in enumerate(self.blocks):
                h = block.ln1(x)
                q = block.q(h).reshape(b,n,HEADS,WIDTH).transpose(1,2)
                k = block.k(h).reshape(b,n,HEADS,WIDTH).transpose(1,2)
                v = block.v(h).reshape(b,n,HEADS,WIDTH).transpose(1,2)
                weights = torch.softmax((q @ k.transpose(-1,-2) / WIDTH**0.5).masked_fill(~mask,float("-inf")),dim=-1)
                x = x + block.o((weights @ v).transpose(1,2).reshape(b,n,D))
                if i < 5:
                    x = x + block.ff2(nn.functional.gelu(block.ff1(block.ln2(x))))
            q = x[:,-1,:]
            if self.architecture == "M0":
                delta = self.dense2(nn.functional.gelu(self.dense1(q)))
            else:
                queries = q[:,None,:] + self.role_queries[None,:,:]
                weights = torch.softmax(queries @ self.key(x).transpose(1,2) / D**0.5,dim=-1)
                u,v = (weights @ self.value(x)).unbind(dim=1)
                z = self.u(u) * self.v(v)
                delta = self.combine(torch.cat((u,v,z),dim=-1))
            return self.output(self.final_ln(q + delta))
    return Candidate()

def optimizer_spec():
    # Existing primitives remain the authority; no optimizer constructed here.
    return {"factory":pp.make_optimizer,"schedule":pp.warmup_cosine_multiplier,
            "peak_lr":0.0005,"updates":64,"clip_norm":1.0,"betas":(0.9,0.95),
            "eps":1e-8,"matrix_decay":0.01,"vector_decay":0.0}
