#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_seed_inventory.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: loandria <loandria@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/30 12:04:17 by loandria            #+#    #+#            #
#   Updated: 2026/04/30 12:04:44 by loandria           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def ft_seed_inventory(name: str, quant: int, unit: str) -> None:
    if unit == "packets":
        var = f"{quant} packets available"
        print(f"{name.capitalize()} seeds: {var}")
    elif unit == "grams":
        var = f"{quant} grams total"
        print(f"{name.capitalize()} seeds: {var}")

    elif unit == "area":
        var = f"covers {quant} square meters"
        print(f"{name.capitalize()} seeds: {var}")
    else:
        var = ("Unknown unit type")
        print(f"{var}")
