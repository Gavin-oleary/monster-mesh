# Adult Kruthik: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / M / 2 |
| Statblocks | MPMM /monster/1, MTF /monster/1 |
| Body plan family | many_legged |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 152 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 90.0 cm (space 5 ft) |
| Movement | walk 40 ft, burrow 20 ft, climb 40 ft |

## Appearance

Canon: 5e/5.5e.

- Vaguely dog-like reptile covered in silvery chitin plates; reptilian head mostly serrated mandibles. `[kruthik.lore.01]`
- Six limbs of bone and chitin; front and rear limbs end in long scythes. `[kruthik.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.kruthik.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_burrow | move | required | burrow |
| move_climb | move | required | climb |
| attack_stab | attack | required | action:Stab |
| attack_spike | attack | required | action:Spike |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Hunts in packs; adults throw toxic spikes before closing to melee. `[kruthik.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
