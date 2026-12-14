"""Static, unexecuted candidate. Tensor backend injected by caller.
No tensor library imported, no module constructed at import time.
Backend/runtime pin and actual parity remain HOLD.
"""

def make_model(torch, block_factory, *, architecture, checkpoint_id):
    if architecture not in ('A', 'B', 'C') or not isinstance(checkpoint_id, str) or not checkpoint_id:
        raise ValueError('model identity')
    nn = torch.nn
    d = 112

    class CommonModel(nn.Module):
        def __init__(self):
            super().__init__()
            self.tokens = nn.Embedding(512, d)
            self.positions = nn.Embedding(256, d)
            self.kinds = nn.Embedding(4, d)
            self.patch = nn.Linear(192, d)
            self.blocks = nn.ModuleList([block_factory(torch) for _ in range(6)])
            expected = {'A': 'AttentionBlock', 'B': 'RecurrentBlock', 'C': 'ModularBlock'}[architecture]
            if any(type(block).__name__ != expected for block in self.blocks):
                raise ValueError('architecture factory mismatch')
            self.architecture = architecture
            self.checkpoint_id = checkpoint_id
            self._bound_checkpoint = None
            self._weight_epoch = 0
            self._state_issuer = object()
            self.final_ln = nn.LayerNorm(d, eps=1e-5)
            self.output = nn.Linear(d, 512)
            self.to(device="cpu", dtype=torch.float32)
            # Candidate convention: Xavier uniform for affine and embedding;
            # seed and runtime pin must be bound by future admission.
            for module in self.modules():
                if isinstance(module, (nn.Linear, nn.Embedding)):
                    nn.init.xavier_uniform_(module.weight)
                    if isinstance(module, nn.Linear) and module.bias is not None:
                        nn.init.zeros_(module.bias)
                elif isinstance(module, nn.LayerNorm):
                    nn.init.ones_(module.weight)
                    nn.init.zeros_(module.bias)

        def weight_stamp(self):
            # Non-adversarial custody: normal tensor replacement/in-place updates
            # change identity/version. Direct .data mutation is outside contract.
            return tuple((name,id(value),value._version,tuple(value.shape),
                          str(value.dtype),str(value.device))
                         for name,value in sorted(
                             list(self.named_parameters())+list(self.named_buffers())))

        def bind_checkpoint(self, expected_sha256):
            """Future explicit checkpoint binding; never called during A1.
            Canonical digest covers named CPU FP32 parameter/buffer bytes.
            Runtime pins and the digest algorithm must be separately reviewed.
            """
            import hashlib
            import math
            import struct
            import sys
            if sys.byteorder!="little" or not isinstance(expected_sha256,str) or len(expected_sha256)!=64 or any(ch not in "0123456789abcdef" for ch in expected_sha256):
                raise ValueError("checkpoint digest contract")
            before=self.weight_stamp()
            h=hashlib.sha256(b"TRIA-FP32-CHECKPOINT-V1\x00")
            h.update(self.architecture.encode("ascii"))
            for name,value in sorted(list(self.named_parameters())+list(self.named_buffers())):
                if value.device.type!="cpu" or value.dtype!=torch.float32:
                    raise ValueError("checkpoint tensor dtype/device")
                key=name.encode("utf-8")
                h.update(struct.pack("<I",len(key))); h.update(key)
                h.update(struct.pack("<I",value.ndim))
                for dim in value.shape:
                    h.update(struct.pack("<Q",dim))
                flat=value.detach().contiguous().reshape(-1)
                h.update(struct.pack("<Q",flat.numel()*4))
                for chunk in flat.split(4096):
                    values=chunk.tolist()
                    if any(not math.isfinite(v) for v in values):
                        raise ValueError("nonfinite checkpoint tensor")
                    h.update(struct.pack("<"+str(chunk.numel())+"f",*values))
            actual=h.hexdigest()
            if actual!=expected_sha256 or self.weight_stamp()!=before:
                raise ValueError("checkpoint bytes mismatch")
            self._weight_epoch+=1
            self._state_issuer=object()
            self.checkpoint_id=actual
            self._bound_checkpoint=(actual,before)
            return actual

        def require_weight_binding(self):
            if self._bound_checkpoint is None or self._bound_checkpoint[1]!=self.weight_stamp():
                raise ValueError("unbound or mutated model weights")
            return self._bound_checkpoint[0],self._weight_epoch,self._state_issuer

        def invalidate_weight_binding(self):
            self._bound_checkpoint=None
            self._weight_epoch+=1
            self._state_issuer=object()

        def initial_state(self):
            ref = self.tokens.weight
            return tuple(block.initial_state(ref) for block in self.blocks)

        def _step_payload(self, *, position, kind, token_id, patch_values, states):
            # Low-level graph operation, not a session authority. Use source_path
            # with validated StateEnvelope for measurement/replay.
            # Unpadded single-session reference path; batched/packed parity pending.
            if type(position) is not int or not 0 <= position < 256:
                raise ValueError("position budget")
            if type(kind) is not int or not 0 <= kind < 4:
                raise ValueError("kind")
            if len(states) != 6:
                raise ValueError("state arity")
            if kind == 1:
                if token_id is not None or patch_values is None:
                    raise ValueError("image payload")
                if tuple(patch_values.shape) != (192,):
                    raise ValueError("patch shape")
                if patch_values.device.type != "cpu" or patch_values.dtype != torch.float32:
                    raise ValueError("patch dtype/device")
                x = self.patch(patch_values)
            else:
                if patch_values is not None or type(token_id) is not int or not 0 <= token_id < 512:
                    raise ValueError("token payload")
                x = self.tokens.weight[token_id]
            x = x + self.positions.weight[position] + self.kinds.weight[kind]
            next_states = []
            routing = []
            for block, state in zip(self.blocks, states):
                x, updated, trace = block(x, state)
                next_states.append(updated)
                routing.append(trace)
            query_vector = self.final_ln(x)
            return self.output(query_vector), tuple(next_states), query_vector, tuple(routing)

    return CommonModel()


def greedy_id(logits):
    # torch-style argmax over ascending IDs, first maximum. No parser fallback.
    if tuple(logits.shape) != (512,):
        raise ValueError("native vocabulary shape")
    return int(logits.argmax(dim=0).item())


def rgb_patches(image):
    # Caller supplies FP32 CPU CHW image; row-major patch/CHW flatten convention
    # is a proposal requiring codec acceptance, not a frozen corpus encoding.
    if tuple(image.shape) != (3, 32, 32):
        raise ValueError("RGB shape")
    return tuple(image[:, r:r+8, c:c+8].reshape(192)
                 for r in range(0, 32, 8) for c in range(0, 32, 8))
