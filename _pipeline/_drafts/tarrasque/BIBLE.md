# Tarrasque: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / G / 30 |
| Statblocks | MM /monster/386, XMM /monster/433 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 2134 cm (provisional_lore) |
| Collision capsule | r 136.0 cm, half-height 600.0 cm (space 20 ft) |
| Movement | walk 60 ft, burrow 40 ft, climb 60 ft |

## Appearance

Canon: 5e/5.5e.

- Colossal scaled reptile on two massive legs with a carapace and spikes along its back and a long tail. `[tarrasque.lore.01]`
- Two forward horns on the forehead and a huge toothed maw. `[tarrasque.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.tarrasque.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_burrow | move | required | burrow |
| move_climb | move | required | climb |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_horns | attack | required | action:Horns |
| attack_tail | attack | required | action:Tail |
| attack_frightful_presence | attack | required | action:Frightful Presence |
| attack_swallow | attack | required | action:Swallow |
| attack_thunderous_bellow | attack | required | action:Thunderous Bellow |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Sleeps for ages, then wakes to devour everything; swallows creatures whole and reflects magic. `[tarrasque.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
