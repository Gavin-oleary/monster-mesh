# Gnoll: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | humanoid / M / 1/2 |
| Statblocks | MM /monster/192 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 213 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 106.5 cm (space 5 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Tall, lean hyena-headed humanoid with greenish-grey skin under brown, often spotted fur. `[gnoll.lore.01]`
- A coarse yellowish to reddish-grey mane that bristles when angry. `[gnoll.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.gnoll.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| attack_spear | attack | required | action:Spear |
| attack_longbow | attack | required | action:Longbow |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Quick, ferocious raiders that hunt in packs. `[gnoll.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
