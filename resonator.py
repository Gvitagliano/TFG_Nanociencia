from pathlib import Path

import numpy as np
import gdstk as gds
import config

def feedlines(feedline_dict = dict):
    """
    returns -- dict with feedline TL signal and keepout with coupling distance
    """
    feed = feedline_dict

    feedline_out = gds.FlexPath([
        (0, 0),
        (feed["feed_length"], 0),
    ],
    feed["feed_width"] + feed["feed_gap"],
    simple_path=True
    )

    feedline_signal = gds.FlexPath([
        (0, 0),
        (feed["feed_length"], 0),
    ],
    feed["feed_width"],
    simple_path=True
    )

    feedline = gds.boolean(feedline_out, feedline_signal, "not")

    return feedline

def resonators(resonator_dict = dict):
    '''
    returns -- dict with polygons for a resonator's signal and keepout
    '''

    res = resonator_dict

    n_meanders = (res["total_length"] - res["coupling"]) // (2 * res["meander_length"] + 2 * np.pi * res["meander_radius"])

    residue = res["total_length"] - res["coupling"] - ((2 * n_meanders - 1) * 2 * np.pi * res["meander_radius"]) - (((2 * n_meanders) - 2) * res["meander_length"])

    resonator_out = gds.FlexPath([
        (0, 0), 
        (res["coupling"], 0),  
    ],
        res["width"] + 2 * res["gap"],
        simple_path=True
        )
    
    resonator_out.arc(res["meander_radius"], - 0.5 * np.pi, 0.5 * np.pi)

    resonator_out.segment([
        (0, 0), 
        (-res["meander_length"], 0)
        ], 
        res["width"] + 2 * res["gap"], 
        relative=True
        )

    for i in range(0, int(n_meanders - 1)):
        if i in range(int(n_meanders - 2)):
            resonator_out.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

            resonator_out.segment([
                (0, 0), (res["meander_length"], 0)
            ],
            res["width"] + 2 * res["gap"],
            relative=True
            )

            resonator_out.arc(res["meander_radius"], -0.5 * np.pi, 0.5 * np.pi)

            resonator_out.segment([
                (0, 0), (-res["meander_length"], 0)
            ],
            res["width"] + 2 * res["gap"],
            relative=True
            )
        else:
            if residue <= res["meander_length"]:
                resonator_out.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

                resonator_out.segment([
                    (0, 0), (res["meander_length"], 0)
                ],
                res["width"] + 2 * res["gap"],
                relative=True
                )

                resonator_out.arc(res["meander_radius"], -0.5 * np.pi, 0.5 * np.pi)

                resonator_out.segment([
                    (0, 0), (- float(f"{residue:.3g}") - res["gap"], 0)
                ],
                res["width"] + 2 * res["gap"],
                relative=True
                )

            elif residue > res["meander_length"] and residue < np.pi * res["meander_radius"] + res["meander_length"]:
                resonator_out.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

                resonator_out.segment([
                    (0, 0), (res["meander_length"], 0)
                ],
                res["width"] + 2 * res["gap"],
                relative=True
                )

                resonator_out.arc(res["meander_radius"], -0.5 * np.pi, 0.5 * np.pi)

                resonator_out.segment([
                    (0, 0), 
                    (- res["meander_length"], 0)
                ],
                res["width"] + 2 * res["gap"],
                relative=True
                )

                resonator_out.arc(res["meander_radius"], -0.5 * np.pi, - 0.5 - ((float(f"{residue:.3g}") - res["meander_length"] + res["gap"])/(np.pi * res["meander_radius"])) * np.pi)

            elif residue > res["meander_length"] + np.pi * res["meander_radius"] and residue < np.pi * res["meander_radius"] + 2 * res["meander_length"]:
                resonator_out.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

                resonator_out.segment([
                    (0, 0), (res["meander_length"], 0)
                ],
                res["width"] + 2 * res["gap"],
                relative=True
                )

                resonator_out.arc(res["meander_radius"], -0.5 * np.pi, 0.5 * np.pi)

                resonator_out.segment([
                    (0, 0), 
                    (- res["meander_length"], 0)
                ],
                res["width"] + 2 * res["gap"],
                relative=True
                )

                resonator_out.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

                resonator_out.segment([
                    (0, 0), (float(f"{residue:.3g}") + res["gap"] - res["meander_length"] - np.pi * res["meander_radius"] + res["gap"], 0)
                ],
                res["width"] + 2 * res["gap"],
                relative=True
                )

            else:
                resonator_out.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

                resonator_out.segment([
                    (0, 0), (res["meander_length"], 0)
                ],
                res["width"] + 2 * res["gap"],
                relative=True
                )

                resonator_out.arc(res["meander_radius"], -0.5 * np.pi, 0.5 * np.pi)

                resonator_out.segment([
                    (0, 0), 
                    (- res["meander_length"], 0)
                ],
                res["width"] + 2 * res["gap"],
                relative=True
                )

                resonator_out.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

                resonator_out.segment([
                    (0, 0), (res["meander_length"], 0)
                ],
                res["width"] + 2 * res["gap"],
                relative=True
                )

                resonator_out.arc(res["meander_radius"], -0.5 * np.pi, - 0.5 + ((float(f"{residue:.3g}") - 2 * res["meander_length"] - np.pi * res["meander_radius"] + res["gap"])/(np.pi * res["meander_radius"])) * np.pi)


    resonator_signal = gds.FlexPath([
        (0, 0), 
        (res["coupling"], 0),  
    ],
        res["width"],
        simple_path=True
        )

    resonator_signal.arc(res["meander_radius"], - 0.5 * np.pi, 0.5 * np.pi)

    resonator_signal.segment([(-res["meander_length"], 0)], 
        res["width"], relative=True)

    for i in range(0, int(n_meanders - 1)):
        if i in range(int(n_meanders - 2)):
            resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

            resonator_signal.segment([
                (0, 0), (res["meander_length"], 0)
            ],
            res["width"],
            relative=True
            )

            resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, 0.5 * np.pi)

            resonator_signal.segment([
                (0, 0), (-res["meander_length"], 0)
            ],
            res["width"],
            relative=True
            )

        else:
            if residue <= res["meander_length"]:
                resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

                resonator_signal.segment([
                    (0, 0), (res["meander_length"], 0)
                ],
                res["width"],
                relative=True
                )

                resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, 0.5 * np.pi)

                resonator_signal.segment([
                    (0, 0), (- float(f"{residue:.3g}") - res["gap"], 0)
                ],
                res["width"],
                relative=True
                )

            elif residue > res["meander_length"] and residue < np.pi * res["meander_radius"] + res["meander_length"]:
                resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

                resonator_signal.segment([
                    (0, 0), (res["meander_length"], 0)
                ],
                res["width"],
                relative=True
                )

                resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, 0.5 * np.pi)

                resonator_signal.segment([
                    (0, 0), 
                    (- res["meander_length"], 0)
                ],
                res["width"],
                relative=True
                )

                resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, - 0.5 - ((float(f"{residue:.3g}") - res["meander_length"])/(np.pi * res["meander_radius"])) * np.pi)

            elif residue > res["meander_length"] + np.pi * res["meander_radius"] and residue < np.pi * res["meander_radius"] + 2 * res["meander_length"]:
                resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

                resonator_signal.segment([
                    (0, 0), (res["meander_length"], 0)
                ],
                res["width"],
                relative=True
                )

                resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, 0.5 * np.pi)

                resonator_signal.segment([
                    (0, 0), 
                    (- res["meander_length"], 0)
                ],
                res["width"],
                relative=True
                )

                resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

                resonator_signal.segment([
                    (0, 0), (float(f"{residue:.3g}") + res["gap"] - res["meander_length"] - np.pi * res["meander_radius"], 0)
                ],
                res["width"],
                relative=True
                )

            else:
                resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

                resonator_signal.segment([
                    (0, 0), (res["meander_length"], 0)
                ],
                res["width"],
                relative=True
                )

                resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, 0.5 * np.pi)

                resonator_signal.segment([
                    (0, 0), 
                    (- res["meander_length"], 0)
                ],
                res["width"],
                relative=True
                )

                resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

                resonator_signal.segment([
                    (0, 0), (res["meander_length"], 0)
                ],
                res["width"],
                relative=True
                )

                resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, - 0.5 + ((float(f"{residue:.3g}") - 2 * res["meander_length"] - np.pi * res["meander_radius"])/(np.pi * res["meander_radius"])) * np.pi)


    resonator = gds.boolean(resonator_out, resonator_signal, "not")

    return resonator

def launchers(launcher_dict = dict, feedline_dict = dict):
    """
    returns -- dict with launcher geometry and positioning at the ends of feedline
    """

    launch = launcher_dict
    feed = feedline_dict

    launcher_in = gds.Polygon([
        (0, 0),
        (0, 0.5 * feed["feed_width"]),
        (- launch["taper_length"], 0.5 * launch["launcher_width"]),
        (- launch["taper_length"] - launch["launcher_length"], 0.5 * launch["launcher_width"]),
        (- launch["taper_length"] - launch["launcher_length"], - 0.5 * launch["launcher_width"]),
        (- launch["taper_length"], - 0.5 * launch["launcher_width"]),
        (0, - 0.5 * feed["feed_width"]),
    ])

    launcher_out = gds.Polygon([
        (0, 0),
        (0, 0.5 * feed["feed_width"] + 0.5 * feed["feed_gap"]),
        (- launch["taper_length"], 0.5 * launch["launcher_width"] + 0.5 * launch["launcher_gap"]),
        (- launch["taper_length"] - launch["launcher_length"] - 0.5 * launch["launcher_gap"], 0.5 * launch["launcher_width"] + 0.5 * launch["launcher_gap"]),
        (- launch["taper_length"] - launch["launcher_length"] - 0.5 * launch["launcher_gap"], - 0.5 * launch["launcher_width"] - 0.5 * launch["launcher_gap"]),
        (- launch["taper_length"], - 0.5 * launch["launcher_width"] - 0.5 * launch["launcher_gap"]),
        (0, - 0.5 * feed["feed_width"] - 0.5 * feed["feed_gap"]),
    ])
    
    launcher = gds.boolean(launcher_out, launcher_in, "not")

    return launcher

def chip(library, **components):
    """
    returns -- top cell with ground patterning
    """

    # Create cells inside the library so they are written to the GDS file.
    RES_MATRIX = library.new_cell("RESONATORS")
    RES = library.new_cell("RESONATOR")
    LAUNCH = library.new_cell("LAUNCHER")
    FEED = library.new_cell("FEEDLINE")
    TOP = library.new_cell("TOP")

    # Add the corresponding part to its cell

    RES.add(*resonators(components["resonator"])) # I need to add them with a loop 
    LAUNCH.add(*launchers(components["launcher"], components["feedline"]))
    FEED.add(*feedlines(components["feedline"]))

    # Position the components in a chip
    ref_feed = gds.Reference(FEED, (0, 0))
    ref_launch1 = gds.Reference(LAUNCH, (0, 0))
    ref_launch2 = gds.Reference(LAUNCH, (components["feedline"]["feed_length"], 0), rotation=np.pi )
    ref_res = gds.Reference(RES, (components["resonator"]["launcher_dist"], components["feedline"]["ground"] + 0.5 * components["resonator"]["width"] + 0.5 * components["feedline"]["feed_width"] + 0.5 * components["resonator"]["gap"] + 0.5 * components["feedline"]["feed_gap"]))

    # Add them to the top cell

    TOP.add(ref_feed, ref_launch1, ref_launch2, ref_res)

    return TOP


def compilation():
    """
    returns -- none
    Generates GDSII file with resonator chip
    """

    lib = gds.Library()

    chip(
        lib,
        feedline=config.FEEDLINE,
        launcher=config.LAUNCHERS,
        resonator=config.RESONATOR,
    )

    # Save next to this script so the output path is consistent.
    output_path = Path(__file__).with_name("resonator_tests.gds")
    lib.write_gds(output_path)

if __name__ == "__main__":
    compilation()
