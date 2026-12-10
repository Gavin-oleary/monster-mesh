# Stone Golem: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | construct / L / 10 |
| Statblocks | MM /monster/373, XMM /monster/419 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 274 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 137.0 cm (space 10 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Bipedal humanoid statue carved from a single block of hard stone, styled to suit its maker. `[stone-golem.lore.01]`
- Almost never carries weapons or armour. `[stone-golem.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.stone_golem.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_slam | attack | required | action:Slam |
| attack_slow | attack | required | action:Slow |
| attack_force_bolt | attack | required | action:Force Bolt |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Fights only with its fists and brute strength; can slow foes with magic. `[stone-golem.lore.04]`
- Emotionless and obedient; can wait dormant as a statue until hostile action wakes it. `[stone-golem.lore.05]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
