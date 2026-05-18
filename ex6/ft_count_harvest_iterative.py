#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_count_harvest_iterative.py                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: loandria <loandria@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/30 12:02:19 by loandria            #+#    #+#            #
#   Updated: 2026/05/15 14:12:48 by loandria           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_count_harvest_iterative():
    Days = int(input("Days until harvest: "))
    for i in range(1, Days + 1):
        print(f"Day {i}")
    print("Harvest time!")
