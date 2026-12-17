import os

TEXT = """Vanilla-Coffee Room Scent (one big batch, room use only)

You need: 120 g whole coffee beans, 60 g dried used coffee grounds, 40 g brown sugar, 20 g vanilla sugar (or 2 split vanilla pods), 10 g ground cinnamon, 5 g cocoa powder, 500 ml water.

1. Put everything in a saucepan and bring it to the gentlest simmer.
2. Keep it barely bubbling on the lowest heat for 45 minutes, topping up with 100 ml water whenever it drops below half.
3. Cool 10 minutes, pour into a wide heatproof bowl, and set it in the room with the beans in a small dish beside it.
4. Re-simmer the same batch 20 minutes next day to refresh it, then compost it.

It smells like a warm cafe corner: toasted coffee, soft vanilla, a whisper of cinnamon. Never on skin; never leave the pan unattended."""

def main():
    try:
        os.makedirs('/output', exist_ok=True)
        path = '/output/entry.txt'
        with open(path, 'w', encoding='utf-8') as f:
            f.write(TEXT)
    except OSError:
        os.makedirs('output', exist_ok=True)
        with open(os.path.join('output', 'entry.txt'), 'w', encoding='utf-8') as f:
            f.write(TEXT)
    print(TEXT)
    print('--- chars:', len(TEXT))

if __name__ == '__main__':
    main()
