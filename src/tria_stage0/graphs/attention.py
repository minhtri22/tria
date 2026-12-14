"""A: incremental causal attention reference; unexecuted static source."""

def make_block(torch):
    nn = torch.nn
    d, heads, width = 112, 4, 28

    class AttentionBlock(nn.Module):
        def __init__(self):
            super().__init__()
            self.ln1, self.ln2 = nn.LayerNorm(d), nn.LayerNorm(d)
            self.q, self.k, self.v, self.o = (nn.Linear(d, d) for _ in range(4))
            self.ff1, self.ff2 = nn.Linear(d, 4*d), nn.Linear(4*d, d)

        def initial_state(self, ref):
            return (ref.new_empty((0, heads, width)), ref.new_empty((0, heads, width)))

        def forward(self, x, state):
            keys, values = state
            if keys.shape != values.shape or keys.ndim != 3 or tuple(keys.shape[1:]) != (heads, width) or keys.shape[0] >= 256:
                raise ValueError("invalid KV state")
            n = self.ln1(x)
            q = self.q(n).reshape(heads, width)
            k = torch.cat((keys, self.k(n).reshape(1, heads, width)), dim=0)
            v = torch.cat((values, self.v(n).reshape(1, heads, width)), dim=0)
            weights = torch.softmax(torch.einsum("hd,thd->ht", q, k) / (width ** 0.5), dim=-1)
            attended = torch.einsum("ht,thd->hd", weights, v).reshape(d)
            y = x + self.o(attended)
            out = y + self.ff2(torch.nn.functional.gelu(self.ff1(self.ln2(y))))
            return out, (k, v), {"kv_positions": int(k.shape[0])}

    return AttentionBlock()
