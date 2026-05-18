#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_harvest_total.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: loandria <loandria@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/30 12:05:25 by loandria            #+#    #+#            #
#   Updated: 2026/05/18 12:58:17 by loandria           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_harvest_total():
    D1 = input("Day 1 harvest: ")
    D2 = input("Day 2 harvest: ")
    D3 = input("Day 3 harvest: ")
    result = int(D1) + int(D2) + int(D3)
    print(f"Total harvest: {result}")
