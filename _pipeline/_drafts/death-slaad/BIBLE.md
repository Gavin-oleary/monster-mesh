# Death Slaad: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | aberration / M / 10 |
| Statblocks | MM /monster/100, XMM /monster/119 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 244 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 122.0 cm (space 5 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Hulking toad-like humanoid, looks the same as a grey slaad. `[death-slaad.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.death_slaad.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite (Slaad Form Only) |
| attack_claws | attack | required | action:Claws (Slaad Form Only) |
| attack_greatsword | attack | required | action:Greatsword |
| attack_chaos_blade | attack | required | action:Chaos Blade |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Cruel and bent on spreading the slaad plague. `[death-slaad.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
