# Gray Slaad: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | aberration / M / 9 |
| Statblocks | MM /monster/202, XMM /monster/223 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 183 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 91.5 cm (space 5 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Small, lean frog-like humanoid with long clawed fingers and grey skin. `[gray-slaad.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.gray_slaad.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite (Slaad Form Only) |
| attack_claws | attack | required | action:Claws (Slaad Form Only) |
| attack_greatsword | attack | required | action:Greatsword |
| attack_chaos_claw | attack | required | action:Chaos Claw |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Swift and serves death slaadi. `[gray-slaad.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
