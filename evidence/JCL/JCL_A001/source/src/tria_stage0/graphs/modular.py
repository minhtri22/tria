"""C: top-one expert routing and explicit session-local slots. Unexecuted."""

def make_block(torch):
    nn = torch.nn
    d = 112

    class ModularBlock(nn.Module):
        def __init__(self):
            super().__init__()
            self.ln1, self.ln2 = nn.LayerNorm(d), nn.LayerNorm(d)
            self.q, self.k, self.v, self.o = (nn.Linear(d, d) for _ in range(4))
            self.router = nn.Linear(d, 4)
            self.experts = nn.ModuleList([
                nn.Sequential(nn.Linear(d, d), nn.GELU(), nn.Linear(d, d))
                for _ in range(4)
            ])
            self.register_buffer("addresses", torch.eye(8, d, dtype=torch.float32),
                                 persistent=False)

        def initial_state(self, ref):
            return ref.new_zeros((8, d))

        def forward(self, x, slots):
            if tuple(slots.shape) != (8, d):
                raise ValueError("slot shape")
            q = self.q(self.ln1(x))
            keys = self.k(slots + self.addresses)
            values = self.v(slots)
            scores = (keys @ q) / (d ** 0.5)
            read_weights = torch.softmax(scores, dim=0)
            slot_id = int(scores.argmax(dim=0).item())
            y = x + self.o(read_weights @ values)
            n = self.ln2(y)
            probabilities = torch.softmax(self.router(n), dim=0)
            expert_id = int(probabilities.argmax(dim=0).item())
            selected = probabilities[expert_id]
            # Forward multiplier exactly 1; derivative of selected probability.
            gain = 1 + (selected - selected.detach())
            out = y + gain * self.experts[expert_id](n)
            # Functional replacement avoids in-place mutation of the old state.
            replacement = (slots[slot_id] + out) / 2
            next_slots = torch.stack([
                replacement if j == slot_id else slots[j] for j in range(8)
            ], dim=0)
            return out, next_slots, {"expert_id": expert_id, "slot_id": slot_id,
                                     "slot_reads": 8, "slot_writes": 1}

    return ModularBlock()
