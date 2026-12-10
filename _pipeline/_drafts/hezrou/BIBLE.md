# Hezrou: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / L / 8 |
| Statblocks | MM /monster/220, XMM /monster/242 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 244 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 122.0 cm (space 10 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Demon like a hulking humanoid toad, with arms and clawed hands instead of forelegs. `[hezrou.lore.01]`
- Wide maw of blunt crushing teeth; a row of long spikes down the back. `[hezrou.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.hezrou.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| attack_claws | attack | required | action:Claws |
| attack_rend | attack | required | action:Rend |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Moves on two feet or on all fours but always fights upright; drives dretch mobs forward; gives off a sickening stench. `[hezrou.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
