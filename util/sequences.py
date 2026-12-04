def subsequences(sequence, length: int):
    return [sequence[i:i + length] for i in range(0, len(sequence), length)]