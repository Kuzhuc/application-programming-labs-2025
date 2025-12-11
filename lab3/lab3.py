import argparse

import audio_module as am


def parse_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-i", "--input", type=str, help="input file name", default="audio.mp3"
    )
    parser.add_argument(
        "-o", "--output", type=str, help="output file name", default="output.mp3"
    )
    parser.add_argument("-g", "--gain", type=float, help="gain value", default=0.2)
    return parser.parse_args()


def main():
    args = parse_arguments()
    try:
        am.increase_amplitude(args.input, args.output, args.gain)
        am.visualize(args.input)
        am.visualize(args.output)
    except FileNotFoundError as exc:
        print(exc)
    except Exception as exc:
        print("Error: ", exc)
    return 0


if __name__ == "__main__":
    main()
