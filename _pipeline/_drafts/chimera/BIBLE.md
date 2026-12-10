# Chimera: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 6 |
| Statblocks | MM /monster/80, XMM /monster/93 |
| Body plan family | winged_quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 300 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 30 ft, fly 60 ft |

## Appearance

Canon: 5e/5.5e.

- Goat hindquarters, lion forequarters and dragon wings, with three heads: goat, lion and dragon. `[chimera.lore.01]`
- The dragon head usually resembles a red dragon. `[chimera.lore.04]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.chimera.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_bite | attack | required | action:Bite |
| attack_horns | attack | required | action:Horns |
| attack_claws | attack | required | action:Claws |
| attack_fire_breath | attack | required | action:Fire Breath |
| attack_claw | attack | required | action:Claw |
| attack_ram | attack | required | action:Ram |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Cruel predator that enjoys tormenting prey. `[chimera.lore.05]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
