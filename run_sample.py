from footballist_tracker import TeamAwareTracker

tracker = TeamAwareTracker(
    sam_checkpoint="./models/sam_vit_b_01ec64.pth",
    model_type="vit_b",
    # sam_checkpoint="./models/sam_vit_h_4b8939.pth",
    # model_type="vit_h",
)

tracker.track_video_with_evaluation_multi_player(
    video_path="./clips/test (26).mp4",
    output_path="./output_tracked.mp4",
    results_dir="./results",
)
