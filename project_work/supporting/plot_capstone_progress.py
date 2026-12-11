"""Plot the initial best and weekly portal outputs for the BBO capstone.

The values below are transcribed from the cumulative Week 13 record
(original observations plus portal outputs from Weeks 1–13).

Requirements: numpy, matplotlib
Run: python plot_capstone_progress.py
The PNG is written beside this script.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


INITIAL_BEST = {
    "F1": 7.710875115e-16,
    "F2": 0.611205216,
    "F3": -0.034835313,
    "F4": -4.025542282,
    "F5": 1088.859618196,
    "F6": -0.714264948,
    "F7": 1.364968304,
    "F8": 9.598482003,
}

WEEKLY_OUTPUTS = {
    "F1": [7.709397205e-16, 7.831503688340229e-16, 6.645996433858816e-16,
           7.513867685425327e-16, 4.041191330288987e-13, 1.1626016641555951e-13,
           6.9457066084231195e-15, 5.803315472230092e-13, 6.956728776334654e-13,
           7.6889291971285e-13, -3.8099768844226043e-41, -3.501502e-30,
           1.4888416114551438e-29],
    "F2": [0.285861592, 0.6898318809204292, 0.5049697900139412, 0.5961208295769431,
           0.6499212492519839, 0.5816397734360063, 0.5464105429090778,
           0.6011504336952722, 0.6115327417692014, 0.5972726399569299,
           0.6193588596082606, 0.526653302, 0.5950223875108493],
    "F3": [-0.027375645, -0.04203023683299714, -0.030219649713843423,
           -0.04984046491433152, -0.39820064255788024, -0.05039186626748979,
           -0.013898556666118583, -0.02130365500639359, -0.022008779393223096,
           -0.03071458290599969, -0.029667181637644265, -0.075413455,
           -0.008857110391011853],
    "F4": [-4.063231731, -4.029703746081889, -3.996827359512991,
           -0.15082358590214495, 0.5015103143906221, -1.0703836216030136,
           -1.9074904006450626, 0.3541934403247926, 0.4918725441689067,
           0.49468938206876745, 0.6017912810818484, 0.460261803,
           -0.26542374670932345],
    "F5": [1321.761858822, 1086.8252773616248, 1188.461508503612,
           3099.5731007238273, 1386.8955477749887, 3943.6050439300657,
           5833.796207374595, 5931.056863459192, 6045.060192983037,
           6102.735570024084, 6917.275350873758, 1157.760224,
           158.11644236425093],
    "F6": [-0.544254458, -0.6064718141181631, -0.645207543215409,
           -1.2018003679754843, -1.1616262389136862, -0.40462988169177844,
           -0.9835920364008406, -0.33452830903563097, -0.4855003884904683,
           -0.41415025220881585, -1.019454583870667, -1.208383717,
           -0.417564300048055],
    "F7": [1.308406238, 1.3602095790970847, 1.4063113239014837,
           1.8049588843273305, 1.0997446993412787, 1.9019469938623517,
           2.1493219927147833, 2.2382263170725434, 2.2448460219898605,
           2.2512914404139366, 2.444720341293392, 2.788734991,
           1.6913971153606657],
    "F8": [9.6093, 9.5989221, 9.6004534, 9.9271901204439, 9.8365785047729,
           9.758517416988, 9.9196469963289, 9.924381, 9.929735, 9.9297404,
           9.9499807908769, 9.961928287, 9.9029841504601],
}


def main() -> None:
    weeks = np.arange(1, 14)
    x_all = np.arange(0, 14)
    fig, axes = plt.subplots(2, 4, figsize=(20, 11), constrained_layout=False)
    fig.suptitle("Capstone optimisation progress across 13 weeks", fontsize=22,
                 fontweight="bold", y=0.98)
    fig.text(0.5, 0.925,
             "Initial best and actual weekly portal outputs, with best observed result tracked over time",
             ha="center", fontsize=13)

    for ax, (function, weekly) in zip(axes.flat, WEEKLY_OUTPUTS.items()):
        initial = INITIAL_BEST[function]
        best_to_date = np.maximum.accumulate([initial, *weekly])

        ax.scatter([0], [initial], marker="D", s=70, color="#238b57", zorder=4,
                   label="Initial best (Week 0)")
        ax.scatter(weeks, weekly, s=42, color="#bd5a36", zorder=3,
                   label="Weekly portal output")
        ax.step(x_all, best_to_date, where="post", color="#245d84", linewidth=2.5,
                label="Best observed to date")
        ax.axvline(11.5, color="#777777", linestyle=":", linewidth=1.8)
        ax.set_title(function, loc="left", fontsize=17, fontweight="bold")
        ax.set_xlabel("Week")
        ax.set_ylabel("Output")
        ax.set_xlim(-0.25, 13.25)
        ax.set_xticks([0, 3, 6, 9, 12, 13], ["Initial", "3", "6", "9", "12", "13"])
        ax.grid(axis="y", color="#d9d9d9", linewidth=0.8, alpha=0.75)
        ax.spines[["top", "right"]].set_visible(False)
        if function == "F1":
            ax.ticklabel_format(axis="y", style="sci", scilimits=(0, 0))

    handles, labels = axes.flat[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, frameon=False,
               bbox_to_anchor=(0.5, 0.055), fontsize=12)
    fig.text(0.5, 0.018,
             "How to read: green diamond = initial best; orange circles = Weeks 1–13 portal outputs; "
             "blue step line = best value reached so far. Higher is better; each function has its own "
             "output scale. Dotted divider marks the transition to Week 12, when Thompson Sampling "
             "and LogEI were introduced.",
             ha="center", va="bottom", fontsize=10.5, wrap=True)
    fig.subplots_adjust(top=0.87, bottom=0.19, wspace=0.34, hspace=0.42)

    output = Path(__file__).with_name("capstone-optimisation-progress-13-weeks.png")
    fig.savefig(output, dpi=200, bbox_inches="tight", facecolor="white")
    print(f"Saved chart to: {output}")


if __name__ == "__main__":
    main()
