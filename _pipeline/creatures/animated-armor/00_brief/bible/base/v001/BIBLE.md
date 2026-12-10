# Animated Armor: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | construct / M / 1 |
| Statblocks | MM /monster/28, XMM /monster/28 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 183 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 91.5 cm (space 5 ft) |
| Movement | walk 25 ft |

## Appearance

Canon: 5e/5.5e.

- An empty suit of plate armour moved by magic. `[animated-armor.lore.01]`
- Can stand still indefinitely and pass for armour on display. `[animated-armor.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.animated_armor.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_slam | attack | required | action:Slam |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Attacks directly with weapons or slams; no complex tactics. `[animated-armor.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
