# Stirge: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | beast / T / 1/8 |
| Statblocks | MM /monster/371, XMM /monster/417 |
| Body plan family | hover |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | wingspan = 61 cm (provisional_lore) |
| Collision capsule | r 17.0 cm, half-height 30.0 cm (space 2.5 ft) |
| Movement | walk 10 ft, fly 40 ft |

## Appearance

Canon: 5e/5.5e.

- Cross between a bat and a giant mosquito: furry rust-red body, membranous wings, long needle proboscis. `[stirge.lore.01]`
- Four eight-jointed legs ending in pincers; yellowish eyes. `[stirge.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.stirge.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_blood_drain | attack | required | action:Blood Drain |
| attack_proboscis | attack | required | action:Proboscis |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Flies in flocks, latches on with its legs and drains blood until sated. `[stirge.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
