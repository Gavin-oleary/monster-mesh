# Flesh Golem: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | construct / M / 5 |
| Statblocks | MM /monster/143, XMM /monster/156 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 244 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 122.0 cm (space 5 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Humanoid stitched and bolted together from the body parts of several corpses. `[flesh-golem.lore.01]`
- Usually wears only tattered trousers and carries no weapons; moves stiffly. `[flesh-golem.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.flesh_golem.base` | - |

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

- Slams with its fists; may go berserk; lightning heals it and fire makes it falter. `[flesh-golem.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
