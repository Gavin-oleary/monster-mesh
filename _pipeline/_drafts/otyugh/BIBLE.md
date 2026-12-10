# Otyugh: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | aberration / L / 5 |
| Statblocks | MM /monster/301, XMM /monster/331 |
| Body plan family | many_legged |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 244 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Bloated oval body on three stumpy elephant-like legs, with a rock-like hide and a gash of a fang-filled mouth. `[otyugh.lore.01]`
- Two long thorny tentacles ending in spiked pads; a third stalk on top carries the eyes. `[otyugh.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.otyugh.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| attack_tentacle | attack | required | action:Tentacle |
| attack_tentacle_slam | attack | required | action:Tentacle Slam |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Scavenger that lurks in refuse; grapples with tentacles and bites. `[otyugh.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
