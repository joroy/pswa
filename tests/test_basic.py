#!/usr/bin/env python3
"""
Pytest test suite for sound wave analysis verification.
"""

import numpy as np
import pytest
from scipy.io import wavfile

from pswa.sound_analysis.analyzer import (
    get_wave_info,
    load_wave_data,
    analyze_audio_levels,
)


TEST_FILES = [
    "data/space_odyssey_radar.wav",
]


@pytest.mark.parametrize("file_path", TEST_FILES)
def test_sample_rate_matches_scipy(file_path):
    app_info = get_wave_info(file_path)
    scipy_rate, _ = wavfile.read(file_path)

    assert app_info["sample_rate"] == scipy_rate


@pytest.mark.parametrize("file_path", TEST_FILES)
def test_duration_matches_scipy(file_path):
    app_info = get_wave_info(file_path)
    scipy_rate, scipy_data = wavfile.read(file_path)

    scipy_duration = len(scipy_data) / scipy_rate

    assert abs(app_info["duration"] - scipy_duration) < 0.01


@pytest.mark.parametrize("file_path", TEST_FILES)
def test_channel_count_matches_scipy(file_path):
    app_info = get_wave_info(file_path)
    _, scipy_data = wavfile.read(file_path)

    scipy_channels = 1 if len(scipy_data.shape) == 1 else scipy_data.shape[1]

    assert app_info["channels"] == scipy_channels


@pytest.mark.parametrize("file_path", TEST_FILES)
def test_waveform_is_loaded(file_path):
    app_data = load_wave_data(file_path)

    waveform = app_data["waveform"]

    assert len(waveform) > 0


@pytest.mark.parametrize("file_path", TEST_FILES)
def test_waveform_has_audio_content(file_path):
    app_data = load_wave_data(file_path)

    waveform = app_data["waveform"]

    assert np.std(waveform) > 0


@pytest.mark.parametrize("file_path", TEST_FILES)
def test_average_db_is_positive(file_path):
    app_data = load_wave_data(file_path)
    app_levels = analyze_audio_levels(app_data["waveform"])

    assert app_levels["avg_db"] > 0


@pytest.mark.parametrize("file_path", TEST_FILES)
def test_rms_db_is_positive(file_path):
    app_data = load_wave_data(file_path)
    app_levels = analyze_audio_levels(app_data["waveform"])

    assert app_levels["rms_db"] > 0


@pytest.mark.parametrize("file_path", TEST_FILES)
def test_dynamic_range_is_reasonable(file_path):
    app_data = load_wave_data(file_path)
    app_levels = analyze_audio_levels(app_data["waveform"])

    dynamic_range = app_levels["db_range"]["dynamic_range"]

    assert 10 < dynamic_range < 150
