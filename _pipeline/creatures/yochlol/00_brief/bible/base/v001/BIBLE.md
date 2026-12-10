# Yochlol: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / M / 10 |
| Statblocks | MM /monster/431, XMM /monster/485 |
| Body plan family | many_legged |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 213 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 106.5 cm (space 5 ft) |
| Movement | walk 30 ft, climb 30 ft |

## Appearance

Canon: 5e/5.5e.

- Natural form is a pillar of yellow melting ooze like a living candle, with one scarlet eye. `[yochlol.lore.01]`
- Eight writhing tentacles around the body; can also take drow, spider or mist forms. `[yochlol.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.yochlol.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_slam | attack | required | action:Slam (Bite in Spider Form) |
| attack_mist_form | attack | required | action:Mist Form |
| attack_caustic_lash | attack | required | action:Caustic Lash |
| attack_toxic_escape | attack | required | reaction:Toxic Escape |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Handmaiden of Lolth; poisons with slam attacks, shapechanges and turns to mist. `[yochlol.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
