#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_count_harvest_recursive.py                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: loandria <loandria@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/30 12:02:29 by loandria            #+#    #+#            #
#   Updated: 2026/05/15 14:12:55 by loandria           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_count_harvest_recursive():
    Days = int(input("Days until harvest: "))

    def recurse(day: int):
        if day <= 0:
            return
        recurse(day - 1)
        print(f"Day {day}")

    recurse(Days)
    print("Harvest time!")
