# Balor: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / H / 19 |
| Statblocks | MM /monster/41, XMM /monster/48 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 366 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 183.0 cm (space 15 ft) |
| Movement | walk 40 ft, fly 80 ft |

## Appearance

Canon: 5e/5.5e.

- Imposing humanoid demon with deep red skin wreathed in flames and massive bat-like wings. `[balor.lore.01]`
- Fangs and claws; carries a lightning sword and a many-tailed flame whip. `[balor.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.balor.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_longsword | attack | required | action:Longsword |
| attack_whip | attack | required | action:Whip |
| attack_flame_whip | attack | required | action:Flame Whip |
| attack_lightning_blade | attack | required | action:Lightning Blade |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Pulls foes close with its whip and strikes with its sword; explodes when slain. `[balor.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
