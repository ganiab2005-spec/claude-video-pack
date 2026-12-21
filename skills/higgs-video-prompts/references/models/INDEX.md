# Higgsfield video models (snapshot 2026-12-18, from `higgsfield model get`)

Params change often: re-run `higgsfield model get <id>` before use. Full JSON per model is next to this file.

| id | name | resolution | duration | mode | media inputs | notable params |
|---|---|---|---|---|---|---|
| `ad_multiplier` | Ad Multiplier | 480p/720p/1080p | int (default 5) | t2v/omni_reference/video_edit/video_extension | start,end,image,video,audio | generate_audio,extension_mode |
| `ad_multiplier_v2` | Ad Multiplier Recreate | 480p/720p/1080p | - | recreate/sections | image,video | - |
| `bytedance_video_upscale` | Bytedance Video Upscale | 1080p/2k/4k | - | - | video | - |
| `depth_anything_video` | Depth Anything Video | auto/360p/480p/720p/1080p | - | - | video | - |
| `flux_3_video` | FLUX 3 Video | 720p/1080p/2k/4k | int (default 5) | - | start,end,image,video | generate_audio |
| `flux_3_video_edit` | FLUX 3 Video Edit | - | - | - | video | - |
| `fps_boost` | FPS Boost | - | - | - | video | - |
| `gemini_omni` | Gemini Omni Flash | 720p | int (default 8) | - | image,video | - |
| `gemini_omni_flash_1_1` | Gemini Omni Flash 1.1 | 360p/720p/1080p/4k | int (default 8) | text-to-video/image-to-video/reference-to-video/edit | start,end,image,video | - |
| `gemini_omni_flash_1_2` | Gemini Omni Flash 1.2 | 360p/720p/1080p/4k | int (default 8) | text-to-video/image-to-video/reference-to-video/edit/extend | start,end,image,video | - |
| `grok_video` | Grok Video | - | int (default 5) | - | start | - |
| `grok_video_v15` | Grok Video 1.5 | 480p/720p/1080p | int (default 5) | - | start,image,audio | - |
| `grok_video_v15_lite` | Grok Imagine Video 1.5 Lite | 480p/720p/1080p | int (default 5) | - | start | - |
| `happy_horse_video` | Happy Horse Video | 720p/1080p | int (default 5) | - | start | - |
| `happy_wan` | Happy Wan | 480p/720p/1080p | int (default 5) | generate/video_edit/video_extend | start,end,image,video,audio | generate_audio |
| `happy_wan_prime` | Happy Wan Prime | 480p/720p/1080p/4k | int (default 5) | generate/video_edit/video_extend | start,end,image,video,audio | generate_audio |
| `hf_mult_motion_control` | Genjutsu | 480p/720p/1080p | - | - | image,video | - |
| `hf_mult_motion_control_flash` | Genjutsu Lite | 480p/720p/1080p | - | - | image,video | - |
| `hf_mult_replace_object` | Genjutsu | 480p/720p/1080p | - | - | image,video | - |
| `hf_mult_replace_object_flash` | Genjutsu Lite | 720p/1080p/4k | - | - | image,video | - |
| `intone` | Higgsfield Intone | 480p/720p/1080p | - | - | image,audio | - |
| `kling2_6` | Kling 2.6 Video | - | 5/10 | - | start | sound |
| `kling3_0` | Kling v3.0 | - | int (default 5) | std/pro/4k | start,end | sound |
| `kling3_0_turbo` | Kling 3.0 Turbo | 720p/1080p | int (default 5) | - | start | - |
| `kling4_0` | Kling 4.0 | 720p/1080p/4k | int (default 10) | text-to-video/image-to-video/reference-to-video/video-edit | start,end,image,video,kling_element_ids | - |
| `kling_4_0_flash` | Kling 4.0 Flash | 720p | int (default 10) | text-to-video/image-to-video/reference-to-video/video-edit | start,image,video,kling_element_ids | - |
| `kling_4_5_preview` | Kling 4.5 Preview | 480p/1080p | int (default 10) | - | start,end,image | draft,prompt_mode |
| `kling_o3_flf` | Kling 3.0 Omni (Frames) | - | int (default 5) | std/pro/4k | start,end | sound,multi_shots |
| `kling_o3_image_reference` | Kling 3.0 Omni | - | int (default 5) | std/pro/4k | image | sound,multi_shots |
| `kling_video_edit` | Kling 3.0 Omni Edit | - | - | std/pro/4k | image,video | - |
| `magi_2` | MAGI-2 | 1080p | int (default 5) | - | start,end,image,video,audio | generate_audio |
| `minimax_h3` | MiniMax H3 | 2K | int (default 5) | - | start,end,image,video,audio | - |
| `minimax_h3_max` | MiniMax H3 Max | 480p/768p | int (default 5) | - | start,end,image,video,audio | - |
| `minimax_hailuo` | Minimax Hailuo | 512/768/1080 | 6/10 | - | start,end | - |
| `muse_video_2_0` | Muse Video 2.0 | - | int (default 5) | generate/video_edit/video_extend | image,video,audio | - |
| `realtor_studio_video` | Property Studio video | 480p/720p/1080p/4k | int (default 5) | t2v/omni_reference/video_edit/video_extension | start,end,image,video,audio | draft,generate_audio,extension_mode |
| `realtor_studio_video_lite` | Property Studio video | 1080p | int (default 5) | - | start,end,image,video,audio | generate_audio |
| `sam_3_video` | Remove Background | - | - | - | video | - |
| `seedance_2_0` | Seedance 2.0 | 480p/720p/1080p/4k | int (default 5) | std/fast | start,end,image,video,audio | generate_audio,genre |
| `seedance_2_0_mini` | Seedance 2.0 Mini | 480p/720p | int (default 5) | - | start,end,image,video,audio | generate_audio,genre |
| `seedance_2_5` | Seedance 2.5 | 480p/720p/1080p/4k | int (default 5) | t2v/omni_reference/video_edit/video_extension | start,end,image,video,audio | draft,generate_audio,extension_mode |
| `topaz_hyperion_2_5` | Topaz Hyperion 2.5 | - | - | - | video | - |
| `topaz_video` | Topaz | 1080p/2160p | - | - | video | - |
| `veo3_1` | Google Veo 3.1 | - | 4/6/8 | - | start | - |
| `veo3_1_lite` | Google Veo 3.1 Lite | - | 4/6/8 | - | start,end | generate_audio |
| `video_background_remover` | Video Background Remover | - | - | - | video | - |
| `video_deflicker` | Video Deflicker | - | int (default None) | - | - | - |
| `video_upscale` | Video Upscale | - | int (default None) | - | - | - |
| `wan2_6` | Wan 2.6 Video | - | 5/10/15 | - | image,video,audio | - |
| `wan2_7` | Wan 2.7 | 720p/1080p | int (default 5) | - | start,end,audio | - |
| `wan3_0` | Wan 3.0 | 480p/720p/1080p | int (default 5) | - | start,end,image,video,audio | generate_audio |
| `wan3_0_prime` | Wan 3.0 Prime | 480p/720p/1080p | int (default 5) | - | start,end,image,video,audio | generate_audio |
