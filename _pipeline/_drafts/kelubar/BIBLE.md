# Kelubar Demodand: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / M / 13 |
| Statblocks | MPP /monster/31 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 213 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 106.5 cm (space 5 ft) |
| Movement | walk 30 ft, fly 60 ft |

## Appearance

Canon: 5e/5.5e.

- Squat, very broad humanoid with thick lower body, huge hands, a wide oval head and bat-like wings. `[kelubar.lore.01]`
- Knobbed black leathery skin glistening with noxious pale green slime. `[kelubar.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.kelubar.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_bite | attack | required | action:Bite |
| attack_spit_acid | attack | required | action:Spit Acid |
| attack_nauseating_fog | attack | required | bonus:Nauseating Fog |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Sedentary bullies that prefer parley and send lesser demodands to fight for them. `[kelubar.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
