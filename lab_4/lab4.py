import numpy as np
import matplotlib.pyplot as plt
from matplotlib import use
use("TkAgg") # for this file to work in venv
from matplotlib.widgets import Slider, Button, CheckButtons
from scipy.signal import iirfilter, filtfilt

settings = {
  "amplitude": 1.0,
  "frequency": 2.0,
  "phase": 0.0,
  "noise_mean": 0.0,
  "noise_covariance": 0.5
}
settings
t = np.linspace(0, 2 * np.pi, 1000)

def harmonic(t, amplitude, frequency, phase):
  return amplitude * np.sin(frequency * t + phase)

def harmonic_with_noise(pure, noise_mean, noise_covariance):
  noise = np.random.normal(noise_mean, np.sqrt(noise_covariance), len(t))
  return pure + noise

def apply_filter(data, cutoff=10, fs=1000, order=5):
  b, a = iirfilter(N=order, Wn=cutoff, btype='lowpass', analog=False, ftype='butter', fs=fs)
  return filtfilt(b, a, data)

fig, ax = plt.subplots(figsize=(12, 10))
plt.subplots_adjust(left=0.10, bottom=0.50)
pure = harmonic(t, settings['amplitude'], settings['frequency'], settings['phase'])
noisy = harmonic_with_noise(pure, settings['noise_mean'], settings["noise_covariance"])
filtered = apply_filter(noisy)
line_pure, = ax.plot(t, pure, label="Pure")
line_noisy, = ax.plot(t, noisy, label="Noisy")
line_filtered, = ax.plot(t, filtered, label="Filtered")

ax.set_title("Harmonic wave")
ax.legend(loc='lower right')
ax.grid(True)
ax_color = 'blue'

ax_amp = plt.axes([0.15, 0.40, 0.7, 0.03], facecolor=ax_color)
ax_freq = plt.axes([0.15, 0.35, 0.7, 0.03], facecolor=ax_color)
ax_phase = plt.axes([0.15, 0.30, 0.7, 0.03], facecolor=ax_color)
s_amp = Slider(ax_amp, 'Amplitude', 0.1, 2.0, valinit=settings['amplitude'])
s_freq = Slider(ax_freq, 'Frequency', 0.1, 10.0, valinit=settings['frequency'])
s_phase = Slider(ax_phase, 'Phase', 0.0, 2*np.pi, valinit=settings['phase'])

ax_n_mean = plt.axes([0.15, 0.25, 0.7, 0.03], facecolor=ax_color)
ax_n_cov = plt.axes([0.15, 0.20, 0.7, 0.03], facecolor=ax_color)
ax_f_cut = plt.axes([0.15, 0.15, 0.7, 0.03], facecolor=ax_color)
s_n_mean = Slider(ax_n_mean, 'Noise mean', -1.0, 1.0, valinit=settings['noise_mean'])
s_n_cov = Slider(ax_n_cov, 'Noise Covariance', 0.0, 1.0, valinit=settings['noise_covariance'])
s_f_cut = Slider(ax_f_cut, 'Cutoff trequency', 1, 50, valinit=10)

ax_check = plt.axes([0.6, 0.02, 0.3, 0.08])
check = CheckButtons(ax_check, ('Show noise', 'Show filter'), (True, True))

ax_reset = plt.axes([0.05, 0.02, 0.1, 0.05])
button_reset = Button(ax_reset, 'Reset', hovercolor='0.975')

def update(val, component):
  global pure, noisy, filtered

  show_noise = check.get_status()[0]
  show_filtered = check.get_status()[1]
  if not show_noise:
    show_filtered = False

  if component in ["amp", "freq", "phase"]:
    pure = harmonic(t, s_amp.val, s_freq.val, s_phase.val)
    line_pure.set_ydata(pure)

  if show_noise:
    noisy = harmonic_with_noise(pure, s_n_mean.val, s_n_cov.val)
    line_noisy.set_ydata(noisy)
    line_noisy.set_visible(True)
  else:
    line_noisy.set_visible(False)
    
  if show_filtered:
    filtered = apply_filter(noisy, cutoff=s_f_cut.val)
    line_filtered.set_ydata(filtered)
    line_filtered.set_visible(True)
  else:
    line_filtered.set_visible(False)
  
  
  fig.canvas.draw_idle()

def reset(val):
  s_amp.reset()
  s_freq.reset()
  s_phase.reset()
  s_n_mean.reset()
  s_n_cov.reset()
  s_f_cut.reset()

s_amp.on_changed(lambda val: update(val, "amp"))
s_freq.on_changed(lambda val: update(val, "freq"))
s_phase.on_changed(lambda val: update(val, "phase"))
s_n_mean.on_changed(lambda val: update(val, "mean"))
s_n_cov.on_changed(lambda val: update(val, "cov"))
s_f_cut.on_changed(lambda val: update(val, "cut"))
check.on_clicked(lambda val: update(val, "check"))
button_reset.on_clicked(reset)

plt.show()





