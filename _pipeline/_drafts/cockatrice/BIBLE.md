# Cockatrice: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / S / 1/2 |
| Statblocks | MM /monster/85, XMM /monster/98 |
| Body plan family | winged_quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 91 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 60.0 cm (space 5 ft) |
| Movement | walk 20 ft, fly 40 ft |

## Appearance

Canon: 5e/5.5e.

- A chicken-like hybrid with bat wings and a scaly lizard tail. `[cockatrice.lore.01]`
- Grey wings, yellow beak and feet, golden-brown feathers, yellow-green tail scales. `[cockatrice.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.cockatrice.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_bite | attack | required | action:Bite |
| attack_petrifying_bite | attack | required | action:Petrifying Bite |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Its bite petrifies; it attacks wildly when threatened. `[cockatrice.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
