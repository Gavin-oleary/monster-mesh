# Stone Giant: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | giant / H / 7 |
| Statblocks | MM /monster/372, XMM /monster/418 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 549 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 274.5 cm (space 15 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Grey to greyish-brown skin, dark or bluish-grey hair and silver or steel-coloured eyes. `[stone-giant.lore.01]`
- Thinner than a fire giant of the same height; clothes the colour of nearby rock. `[stone-giant.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.stone_giant.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_greatclub | attack | required | action:Greatclub |
| attack_rock | attack | required | action:Rock |
| attack_rock_catching | attack | required | reaction:Rock Catching |
| attack_stone_club | attack | required | action:Stone Club |
| attack_boulder | attack | required | action:Boulder |
| attack_deflect_missile | attack | required | reaction:Deflect Missile |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Reclusive and artistic; fights with a greatclub and throws boulders. `[stone-giant.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
