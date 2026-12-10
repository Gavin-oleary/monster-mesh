# Cloud Giant: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | giant / H / 9 |
| Statblocks | MM /monster/84, XMM /monster/97 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 732 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 366.0 cm (space 15 ft) |
| Movement | walk 40 ft, fly 20 ft, hover 20 ft |

## Appearance

Canon: 5e/5.5e.

- Handsome, well-defined features; skin from milky white to pale sky blue; silvery white or brass hair; iridescent blue eyes. `[cloud-giant.lore.01]`
- Dresses in fine cloth and jewellery rather than armour. `[cloud-giant.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.cloud_giant.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| move_hover | move | required | hover |
| attack_morningstar | attack | required | action:Morningstar |
| attack_rock | attack | required | action:Rock |
| attack_thunderous_mace | attack | required | action:Thunderous Mace |
| attack_thundercloud | attack | required | action:Thundercloud |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Proud and wealthy; fights with a huge morningstar and hurls rocks. `[cloud-giant.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
