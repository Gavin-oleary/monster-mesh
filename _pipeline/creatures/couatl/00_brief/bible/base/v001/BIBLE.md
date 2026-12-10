# Couatl: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | celestial / M / 4 |
| Statblocks | MM /monster/89, XMM /monster/104 |
| Body plan family | serpentine |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 360 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 90.0 cm (space 5 ft) |
| Movement | walk 30 ft, fly 90 ft |

## Appearance

Canon: 5e/5.5e.

- Long feathered serpent with a pair of rainbow-feathered wings. `[couatl.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.couatl.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_bite | attack | required | action:Bite |
| attack_constrict | attack | required | action:Constrict |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Benevolent and truthful; finds lying nearly impossible and hates fiends. `[couatl.lore.02]`
- Curious scholar that seeks out others of its kind to share what it learns. `[couatl.lore.05]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
