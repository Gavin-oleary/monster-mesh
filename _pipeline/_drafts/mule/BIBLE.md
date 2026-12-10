# Mule: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | beast / M / 1/8 |
| Statblocks | MM /monster/279, XMM /monster/310 |
| Body plan family | quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 200 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 90.0 cm (space 5 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Cross between a horse and a donkey, bred as a pack animal; the reference carries packs. `[mule.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.mule.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_hooves | attack | required | action:Hooves |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Sure-footed, hardy and longer-lived than a horse; faster and smarter than a donkey. `[mule.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
