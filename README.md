# Dual Mic Lab · 双通道 PCM 诊断

A streaming WAV analyzer for the host side of a dual-microphone experiment.

```sh
python test.py
python stereo.py capture.wav
```

输入为 16 位双声道 PCM WAV。按 4096 帧分块读取，输出左右峰值、触及数字满幅的样本数、RMS 电平和零延迟余弦相似度。静音通道用 None 表示无法求有限值。

合成测试中左声道振幅为右声道两倍，电平差应为 6.02 dB。两路反相时相似度为 −1。现场录音还会受到声源位置和反射影响，单个数值不能确定接线故障。

计划把 I²S 双槽 DMA 数据导出为 WAV，再用相同声源和固定距离复测。当前覆盖上位机分析与合成样本，未验证麦克风 PCB、采样时钟或 DMA。
