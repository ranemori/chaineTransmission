import numpy as np
import soundfile as sf
from scipy import signal, fft

def transmit_audio(input_file, noise_snr=20, filtre_tx="Aucun", modulation="Aucune", demodulation="Aucune", filtre_rx="Aucun"):
    try:
        audio, samplerate = sf.read(input_file)

        if len(audio.shape) > 1 and audio.shape[1] > 1:
            audio = np.mean(audio, axis=1)

        max_samples = samplerate * 10
        audio = audio[:max_samples]

        if np.max(np.abs(audio)) > 0:
            audio = audio / np.max(np.abs(audio))

        original_audio = audio.copy()

        if filtre_tx != "Aucun":
            audio = apply_filter(audio, filtre_tx, samplerate)

        bits_per_sample = 8
        binary_signal = np.unpackbits(
            np.clip(np.round((audio + 1) * 127.5), 0, 255).astype(np.uint8),
            bitorder='little'
        )

        samples_per_bit = 20
        modulated_signal = audio.copy()
        if modulation != "Aucune":
            modulated_signal = apply_modulation(binary_signal, modulation, samplerate, samples_per_bit)

        noisy_signal = add_noise_snr(modulated_signal, noise_snr)

        demodulated_bits = binary_signal
        if demodulation != "Aucune":
            demodulated_bits_full = apply_demodulation(noisy_signal, demodulation, samplerate, samples_per_bit)
            demodulated_bits = []
            for i in range(0, len(demodulated_bits_full), samples_per_bit):
               bit_block = demodulated_bits_full[i:i+samples_per_bit]
               if len(bit_block) == samples_per_bit:
                   bit = int(np.round(np.mean(bit_block)))
                   demodulated_bits.append(bit)
            demodulated_bits = np.array(demodulated_bits, dtype=np.uint8)
            demodulated_bits = demodulated_bits[:len(binary_signal)]


        received_audio = noisy_signal
        if filtre_rx != "Aucun":
            received_audio = apply_filter(noisy_signal, filtre_rx, samplerate)

        recovered_audio = np.zeros(len(demodulated_bits) // bits_per_sample)
        for i in range(len(recovered_audio)):
            byte = np.packbits(demodulated_bits[i*bits_per_sample:(i+1)*bits_per_sample], bitorder='little')[0]
            recovered_audio[i] = (byte / 127.5) - 1

        min_len = min(len(original_audio), len(recovered_audio))
        recovered_audio = recovered_audio[:min_len]
        original_audio = original_audio[:min_len]

        bits = binary_signal
        noisy_bits = demodulated_bits
        min_length = min(len(bits), len(noisy_bits))
        bits = bits[:min_length]
        noisy_bits = noisy_bits[:min_length]

        return original_audio, recovered_audio, samplerate, bits, noisy_bits

    except Exception as e:
        raise Exception(f"Erreur dans la transmission audio: {str(e)}")


def apply_filter(signal_data, filter_type, samplerate):
    nyquist = samplerate / 2
    sos = None

    if filter_type == "Passe-bas":
        sos = signal.butter(5, min(3000, nyquist * 0.99), btype='low', fs=samplerate, output='sos')
    elif filter_type == "Passe-haut":
        sos = signal.butter(5, max(300, 1), btype='high', fs=samplerate, output='sos')
    elif filter_type == "Passe-bande":
        low = max(300, 1)
        high = min(3000, nyquist * 0.99)
        if low < high:
            sos = signal.butter(5, [low, high], btype='band', fs=samplerate, output='sos')
        else:
            return signal_data
    elif filter_type == "Réjecteur de bande":
        low = max(1000, 1)
        high = min(2000, nyquist * 0.99)
        if low < high:
            sos = signal.butter(5, [low, high], btype='bandstop', fs=samplerate, output='sos')
        else:
            return signal_data

    if sos is not None:
        return signal.sosfiltfilt(sos, signal_data)
    else:
        return signal_data


def add_noise_snr(signal_data, snr_db):
    if snr_db <= 0:
        return signal_data

    signal_power = np.var(signal_data)
    noise_power = signal_power / (10 ** (snr_db / 10))
    noise = np.random.normal(0, np.sqrt(noise_power), len(signal_data))
    return signal_data + noise


def apply_modulation(bits, modulation_type, samplerate, samples_per_bit):
    t = np.arange(len(bits) * samples_per_bit) / samplerate

    if modulation_type == "ASK":
        carrier = np.sin(2 * np.pi * 5000 * t)
        modulated = np.repeat(bits, samples_per_bit) * carrier
        return modulated

    elif modulation_type == "FSK":
        modulated = np.zeros_like(t)
        for i, bit in enumerate(bits):
            start_idx = i * samples_per_bit
            end_idx = (i + 1) * samples_per_bit
            freq = 6000 if bit else 4000
            modulated[start_idx:end_idx] = np.sin(2 * np.pi * freq * t[start_idx:end_idx])
        return modulated

    elif modulation_type == "PSK":
        carrier = np.sin(2 * np.pi * 5000 * t)
        modulated = (np.repeat(bits, samples_per_bit) * 2 - 1) * carrier
        return modulated

    else:
        return np.repeat(bits, samples_per_bit)


def apply_demodulation(signal_data, demodulation_type, samplerate, samples_per_bit):
    t = np.arange(len(signal_data)) / samplerate
    nyquist = samplerate / 2

    if demodulation_type == "ASK":
        carrier = np.sin(2 * np.pi * 5000 * t)
        product = signal_data * carrier
        b, a = signal.butter(5, min(1000, nyquist * 0.99), 'low', fs=samplerate)
        envelope = signal.filtfilt(b, a, product)
        threshold = (np.min(envelope) + np.max(envelope)) / 2
        bits = (envelope > threshold).astype(int)
        return bits

    elif demodulation_type == "FSK":
        b1, a1 = signal.butter(5, [3800, 4200], btype='band', fs=samplerate)
        b2, a2 = signal.butter(5, [5800, 6200], btype='band', fs=samplerate)
        low_pass = signal.filtfilt(b1, a1, signal_data)
        high_pass = signal.filtfilt(b2, a2, signal_data)
        energy_low = np.abs(low_pass)**2
        energy_high = np.abs(high_pass)**2
        bits = (energy_high > energy_low).astype(int)
        return bits

    elif demodulation_type == "PSK":
        carrier = np.sin(2 * np.pi * 5000 * t)
        product = signal_data * carrier
        b, a = signal.butter(5, min(1000, nyquist * 0.99), 'low', fs=samplerate)
        envelope = signal.filtfilt(b, a, product)
        threshold = 0
        bits = (envelope > threshold).astype(int)
        return bits

    else:
        return (signal_data > 0).astype(int)
