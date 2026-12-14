"""B: gated recurrent block with one bias per gate. Unexecuted."""

def make_block(torch):
    nn = torch.nn
    d = 112

    class RecurrentBlock(nn.Module):
        def __init__(self):
            super().__init__()
            self.ln1, self.ln2 = nn.LayerNorm(d), nn.LayerNorm(d)
            self.xr, self.hr = nn.Linear(d, d), nn.Linear(d, d, bias=False)
            self.xz, self.hz = nn.Linear(d, d), nn.Linear(d, d, bias=False)
            self.xn, self.hn = nn.Linear(d, d), nn.Linear(d, d, bias=False)
            self.ff1, self.ff2 = nn.Linear(d, 3*d), nn.Linear(3*d, d)

        def initial_state(self, ref):
            return ref.new_zeros((d,))

        def forward(self, x, h):
            if tuple(h.shape) != (d,):
                raise ValueError("hidden shape")
            n = self.ln1(x)
            r = torch.sigmoid(self.xr(n) + self.hr(h))
            z = torch.sigmoid(self.xz(n) + self.hz(h))
            candidate = torch.tanh(self.xn(n) + self.hn(r * h))
            next_h = (1 - z) * h + z * candidate
            y = x + next_h
            out = y + self.ff2(torch.nn.functional.gelu(self.ff1(self.ln2(y))))
            return out, next_h, {"hidden_reads": 1, "hidden_writes": 1}

    return RecurrentBlock()
