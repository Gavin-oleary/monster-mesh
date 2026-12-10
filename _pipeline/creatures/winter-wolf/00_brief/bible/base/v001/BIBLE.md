# Winter Wolf: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 3 |
| Statblocks | MM /monster/424, XMM /monster/478 |
| Body plan family | quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 244 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 50 ft |

## Appearance

Canon: 5e/5.5e.

- Large wolf with a glistening white or silvery coat. `[winter-wolf.lore.01]`
- Eyes silvery or, more often, very pale blue. `[winter-wolf.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.winter_wolf.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| attack_cold_breath | attack | required | action:Cold Breath |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Hides in snow using its fur as camouflage, circles prey and takes turns attacking; breathes gusts of cold and trips foes. `[winter-wolf.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
