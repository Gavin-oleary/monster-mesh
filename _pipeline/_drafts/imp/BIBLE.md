# Imp: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / T / 1 |
| Statblocks | MM /monster/234, XMM /monster/257 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 61 cm (provisional_lore) |
| Collision capsule | r 17.0 cm, half-height 30.5 cm (space 2.5 ft) |
| Movement | walk 20 ft, fly 40 ft |

## Appearance

Canon: 5e/5.5e.

- A tiny devil, usually dark red, with leathery bat wings and a prehensile tail ending in a stinger. `[imp.lore.01]`
- Small twisting white horns and white fangs. `[imp.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.imp.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_sting | attack | required | action:Sting (Bite in Beast Form) |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Shapeshifts into animals; serves mortals as a familiar and spy. `[imp.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
