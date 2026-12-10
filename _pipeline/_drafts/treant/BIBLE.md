# Treant: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | plant / H / 9 |
| Statblocks | MM /monster/390, XMM /monster/439 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 549 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 274.5 cm (space 15 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- A walking tree with a face in its bark, a trunk split into legs and long branches for arms. `[treant.lore.01]`
- Wood that looks stone-hard but is full of water-carrying tubes; leafy crown. `[treant.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.treant.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_slam | attack | required | action:Slam |
| attack_rock | attack | required | action:Rock |
| attack_hail_of_bark | attack | required | action:Hail of Bark |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Young treants are restless; old ones stand rooted in long contemplation like ordinary trees. `[treant.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
