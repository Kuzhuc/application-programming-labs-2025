import argparse

import module_csv as mc


def parse_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-i", "--input", type=str, help="input file name", default="annotation.csv"
    )
    parser.add_argument(
        "-o", "--output", type=str, help="output file name", default="new_annotation.csv"
    )
    return parser.parse_args()


def main():
    args = parse_arguments()
    try:
        mc.add_column(args.input)
        mc.sort_by_length(args.output)
        mc.visualize(args.output)
    except FileNotFoundError as exc:
        print(exc)
    except Exception as exc:
        print("Error: ", exc)
    return 0


if __name__ == "__main__":
    main()