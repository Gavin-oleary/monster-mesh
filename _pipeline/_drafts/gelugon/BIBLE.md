# Ice Devil: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / L / 14 |
| Statblocks | MM /monster/232, XMM /monster/255 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 366 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 183.0 cm (space 10 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Tall insect-like devil with a pale blue-white carapace, bulging eyes, mandibles and a long spiked tail. `[gelugon.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.gelugon.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| attack_claws | attack | required | action:Claws |
| attack_tail | attack | required | action:Tail |
| attack_wall_of_ice | attack | required | action:Wall of Ice |
| attack_ice_spear | attack | required | action:Ice Spear |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Cold, calculating officer of the infernal armies. `[gelugon.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
