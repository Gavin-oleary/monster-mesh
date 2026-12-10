# Hook Horror: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 3 |
| Statblocks | MM /monster/227, XMM /monster/250 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 274 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 137.0 cm (space 10 ft) |
| Movement | walk 30 ft, climb 30 ft |

## Appearance

Canon: 5e/5.5e (bare chitin) as default; feathered older-edition look as a second variant.

- Vulture-like head with a hooked beak on the torso of an enormous beetle; exoskeleton studded with sharp bony protuberances; long powerful arms and legs ending in curved hooks. `[hook-horror.lore.01]`
- 5.5e: beaked predator whose forelimbs end in massive hook-like claws. `[hook-horror.lore.02]`
- Mottled grey, very thick chitinous exoskeleton; crest of feathers on the neck; front limbs end in 12 in (30 cm) grey metallic blade-like hooks ringed by red feathers; bird-like legs; multifaceted insect eyes. `[hook-horror.lore.03]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| bare | base | yes | `creature.hook_horror.bare` | - |
| feathered | attachment |  | `creature.hook_horror.feathered` | adds a neck feather crest and red feather rings at the hook bases as separate attachment meshes on sockets (neck_02, hand_l, hand_r); same body mesh, skeleton, textures and clips as 'bare' |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_hook | attack | required | action:Hook |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Climbs cliffs and cavern walls with its hooks, ambushes prey from above, hunts in packs against large foes and flees up a wall when a fight goes badly. `[hook-horror.lore.05]`
- Barrels through caves and swings across cavern ceilings. `[hook-horror.lore.06]`
- Echolocates by banging on rocks and its own body and by squawks, screams and clicks; communicates by clacking hooks on exoskeleton or stone, carrying for miles. `[hook-horror.lore.07]`
- Uses its hooked arms to trip opponents; sleeps about half the time and moves sluggishly when not threatened. `[hook-horror.lore.08]`

## Open conflicts

- clan leadership
- creature type

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07, PD-09
