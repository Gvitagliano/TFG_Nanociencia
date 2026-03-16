import numpy as np
import gdstk as gds
import config

def feedline(feedline_dict):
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

    return gds.boolean(feedline_out, feedline_signal, "not")

def resonator(resonator_dict):
    '''
    returns -- dict with polygons for a resonator's signal and keepout
    '''

    res = resonator_dict

    residue = 3 * res["total_length"]

    resonator_out = gds.FlexPath([
        (0, 0), 
        (res["coupling"], 0),  
        #(res["coupling"], residue - 0.5 * np.pi * res["meander_radius"]), 
        #(res["coupling"]-res["meander_length"], residue),
    ],
        res["width"] + res["gap"],
        simple_path=True
        )
    
    resonator_out.arc(res["meander_radius"], - 0.5 * np.pi, 0.5 * np.pi)

    resonator_out.segment([(-res["meander_length"], 0)], 
        res["width"] + res["gap"], relative=True)

    for i in range(0, res["n_meanders"]):
        resonator_out.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

        resonator_out.segment([
            (0, 0), (res["meander_length"], 0)
        ],
        res["width"] + res["gap"],
        relative=True
        )

        resonator_out.arc(res["meander_radius"], -0.5 * np.pi, 0.5 * np.pi)

        resonator_out.segment([
            (0, 0), (-res["meander_length"], 0)
        ],
        res["width"] + res["gap"],
        relative=True
        )    

    resonator_signal = gds.FlexPath([
        (0, 0), 
        (res["coupling"], 0),  
        #(res["coupling"], residue - 0.5 * np.pi * res["meander_radius"]), 
        #(res["coupling"]-res["meander_length"], residue),
    ],
        res["width"],
        simple_path=True
        )

    resonator_signal.arc(res["meander_radius"], - 0.5 * np.pi, 0.5 * np.pi)

    resonator_signal.segment([(-res["meander_length"], 0)], 
        res["width"], relative=True)

    for i in range(0, res["n_meanders"]):
        if i in range(res["n_meanders"] - 1):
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
            resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, -1.5 * np.pi)

            resonator_signal.segment([
                (0, 0), (res["meander_length"], 0)
            ],
            res["width"],
            relative=True
            )

            resonator_signal.arc(res["meander_radius"], -0.5 * np.pi, 0.5 * np.pi)

            resonator_signal.segment([
                (0, 0), (-res["meander_length"] + 0.5 * res["gap"], 0)
            ],
            res["width"],
            relative=True
            )
    


    return {"res_opening": resonator_out, "res_signal": resonator_signal}

def launcher(launcher_dict, feedline_dict):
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
        (- launch["taper_length"], 0.5 * launch["launcher_width"] + 0.5 * feed["feed_gap"]),
        (- launch["taper_length"] - launch["launcher_length"] - 0.5 * feed["feed_gap"], 0.5 * launch["launcher_width"] + 0.5 * feed["feed_gap"]),
        (- launch["taper_length"] - launch["launcher_length"] - 0.5 * feed["feed_gap"], - 0.5 * launch["launcher_width"] - 0.5 * feed["feed_gap"]),
        (- launch["taper_length"], - 0.5 * launch["launcher_width"] - 0.5 * feed["feed_gap"]),
        (0, - 0.5 * feed["feed_width"] - 0.5 * feed["feed_gap"]),
    ])
    
    return [launcher_in, launcher_out]

def compilation(library, polygons = dict):

    cell.add(*gds.boolean(polygons["res_opening"], polygons["res_signal"], "not"))

    cell.add(*launcher(config.LAUNCHERS, config.FEEDLINE))

    # for i in list(polygons.values()) and not polygons["res_signal"] or polygons["res_opening"]:
    #     cell.add(i)

    # Save the library in a GDSII file
    library.write_gds("resonator_tests.gds")


# Creates the library for the GDSII file
lib = gds.Library()

# Creates cell
cell = lib.new_cell("First")

resonador = resonator(config.RESONATOR)

compilation(lib, resonador)