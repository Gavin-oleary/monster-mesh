# Roper: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 5 |
| Statblocks | MM /monster/339, XMM /monster/376 |
| Body plan family | many_legged |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 274 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 137.0 cm (space 10 ft) |
| Movement | walk 10 ft, climb 20 ft |

## Appearance

Canon: 5e/5.5e.

- Looks like a stalagmite or stalactite with one eye and a mouth of stony teeth; six nubs along the body extrude sticky tendrils. `[roper.lore.01]`
- Underside covered in sticky cilia it crawls on. `[roper.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.roper.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_bite | attack | required | action:Bite |
| attack_tendril | attack | required | action:Tendril |
| attack_tentacle | attack | required | action:Tentacle |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Waits for hours with its eye shut, then shoots tendrils that sap strength and reels prey to its mouth with guttural noises. `[roper.lore.04]`
- Moves slowly; climbs walls and hangs from ceilings; regrows severed tendrils quickly. `[roper.lore.05]`

## Open conflicts

- size

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07, PD-11
