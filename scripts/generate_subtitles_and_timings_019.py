#!/usr/bin/env python3
"""
Generate subtitles.srt and build/timings.json for Episode 019:
"Voyager: An Open-Ended Embodied Agent with Large Language Models"
(Guanzhi Wang et al., MineDojo / NVIDIA / Caltech / Stanford / UT Austin, arXiv:2305.16291 / NeurIPS 2023 Spotlight).
"""

import json
import re
from pathlib import Path

ROOT = Path("/home/antigravity/Uwillget/llm-agent-paper-daily")
ISSUE_DIR = ROOT / "papers/019-voyager-embodied-lifelong-learning"
BUILD_DIR = ISSUE_DIR / "build"
BUILD_DIR.mkdir(parents=True, exist_ok=True)

with open(ISSUE_DIR / "script.json", "r", encoding="utf-8") as f:
    script = json.load(f)

def format_srt_time(seconds: float) -> str:
    hrs = int(seconds // 3600)
    mins = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int(round((seconds - int(seconds)) * 1000))
    if millis >= 1000:
        millis = 999
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{millis:03d}"

srt_entries = []
cue_index = 1
current_time = 0.0

timings_data = {
    "paper_id": script["paper_id"],
    "voice": script["voice"],
    "rate": script["rate"],
    "total_duration": 0.0,
    "segments": []
}

for seg in script["segments"]:
    seg_start = current_time
    lead_in = seg.get("lead_in", 0.45)
    tail_pad = seg.get("tail_pad", 0.80)
    
    current_time += lead_in
    seg_cues = []
    
    for idx, line in enumerate(seg["lines"]):
        tts = line["tts"]
        sub = line["sub"]
        pause_after = line.get("pause_after", 0.42)
        
        # Pacing: ~0.258s per Chinese character, ~0.42s per Latin token
        cn_chars = len(re.findall(r'[\u4e00-\u9fff]', tts))
        latin_words = len(re.findall(r'[a-zA-Z0-9]+', tts))
        speech_dur = max(4.2, cn_chars * 0.258 + latin_words * 0.42)
        
        start_t = current_time
        end_t = start_t + speech_dur
        
        srt_entry = f"{cue_index}\n{format_srt_time(start_t)} --> {format_srt_time(end_t)}\n{sub}\n"
        srt_entries.append(srt_entry)
        
        seg_cues.append({
            "cue_index": cue_index,
            "line_index": idx,
            "start": round(start_t, 3),
            "end": round(end_t, 3),
            "speech_dur": round(speech_dur, 3),
            "pause_after": pause_after,
            "tts": tts,
            "sub": sub
        })
        
        cue_index += 1
        current_time = end_t + pause_after
        
    current_time += tail_pad
    seg_end = current_time
    
    timings_data["segments"].append({
        "id": seg["id"],
        "scene_class": seg["scene_class"],
        "title": seg["title"],
        "start": round(seg_start, 3),
        "end": round(seg_end, 3),
        "duration": round(seg_end - seg_start, 3),
        "cues": seg_cues
    })

timings_data["total_duration"] = round(current_time, 3)

# Write subtitles.srt
srt_path = ISSUE_DIR / "subtitles.srt"
srt_path.write_text("\n".join(srt_entries) + "\n", encoding="utf-8")

# Write timings.json
timings_path = BUILD_DIR / "timings.json"
timings_path.write_text(json.dumps(timings_data, ensure_ascii=False, indent=2), encoding="utf-8")

mins = int(current_time // 60)
secs = current_time % 60
print(f"Generated {len(srt_entries)} subtitle cues.")
print(f"Total video duration: {timings_data['total_duration']:.2f}s (~{mins}m {secs:.1f}s)")
print(f"SRT saved to: {srt_path}")
print(f"Timings saved to: {timings_path}")
