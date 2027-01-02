# Yacht & boat clubs

Browse the data at <https://edguy3.github.io/yachtclublist/>

Source data and code are on GitHub at <https://github.com/edguy3/yachtclublist>

Around 2024, original author Devin Beliveau wanted to create an easily accessible collection of yacht and boat club information. In 2026, while making a cruiser contest web page for Liberty Yacht Club, Ed Guy leveraged this page for that work. Since that time, the project has grown further, greatly expanding the number of clubs listed and the functionality.

To be listed, a yacht or boat club needs only a name and a live official website (or Facebook page). Every other field is included when known.

The clublist.yml file contains a list of yachting and boating clubs, with the following information:

* Name
* UUID (a permanent unique identifier for the club)
* City
* State (or province/region outside the US)
* Country
* Date founded (a year, `about <year>` if inexact, or `unknown`)
* Website
* Coordinates (`[latitude, longitude]`)
* Address (street or mailing address with postal code, as the club gives it, omitted if not found)
* Phone (the club's main phone number as the club writes it, omitted if not found)
* Email (the club's published general or office contact address, omitted if not found or if it looks like an individual's)
* VHF (the marine radio channel the club publishes for reaching its office, launch, dock or marina, as a quoted string such as "68"; omitted if not found)
* Guest-moorings (a short summary of what the club's website says about guest or transient moorings, slips or docks for members of other clubs or the public, including when it says there are none; omitted if the site doesn't say. Check with the club before relying on it, since fees and availability change)
* Ownership (`member-owned`, `non-equity`, `for-profit`, `non-profit` or `institutional`, only when the club's name or website says so, or, for `non-profit` US clubs, when IRS records on [ProPublica's Nonprofit Explorer](https://projects.propublica.org/nonprofits/) confirm it)
* Focus (any of `racing`, `cruising`, `instruction`, `social`, `youth`, inferred from how often the club's website mentions each, so treat it as approximate)
* Type (any of `corinthian`, `paper`, `sailing-school`, `junior`, `collegiate`, `military`, only when the club's name or website says so)
* Boat-types (any of `sail`, `power`, `pontoon`, `dinghy`, `keelboat`, `multihull`, `windsurf`, `rowing`, `paddle`, inferred from what the club's website mentions, so treat it as approximate; `pontoon` means pontoon boats, not docks)
* Burgee (name of associated image file, omitted if no burgee was found)
* Description (what the burgee looks like, to help identify a club from its burgee, omitted with the burgee)
* Last update (`YYYY-MM-DD`, the date the entry last changed)
* Last validated (`YYYY-MM-DD`, the date the website last checked out as live, or `unknown` if it has not passed a check)

The images directory contains the burgee image for each club. Some yacht clubs across different states have the same name. In these cases, the state abbreviation has been added to the name.

Devin Beliveau used the data to create a modern website listing clubs across the US. Visit [ycburgees.com](https://www.ycburgees.com).

## Website

`index.html` is a single-file site with statistics and a single search box that finds clubs by name or by a loose description of the burgee. It reads `clublist.yml` and the `images` directory when it loads, so it needs a web server. Run `make serve`, then open <http://localhost:8000/>.

## Status

Devin Beliveau focused on clubs in the US first. The list now covers clubs worldwide, in 138 countries and territories:

* North America: USA, Canada, Mexico, Bermuda, Greenland
* Central America and the Caribbean: Anguilla, Antigua and Barbuda, Aruba, Bahamas, Barbados, Belize, Bonaire, British Virgin Islands, Cayman Islands, Costa Rica, Cuba, Curaçao, Dominican Republic, Grenada, Honduras, Jamaica, Martinique, Montserrat, Saint Lucia, Saint Vincent and the Grenadines, Sint Maarten, Trinidad and Tobago, Turks and Caicos Islands
* South America: Argentina, Brazil, Chile, Colombia, Ecuador, Falkland Islands, French Guiana, Paraguay, Peru, Suriname, Uruguay, Venezuela
* Europe: Albania, Austria, Belgium, Bulgaria, Croatia, Cyprus, Czech Republic, Denmark, Estonia, Faroe Islands, Finland, France, Georgia, Germany, Gibraltar, Greece, Guernsey, Hungary, Iceland, Ireland, Isle of Man, Italy, Jersey, Latvia, Lithuania, Luxembourg, Malta, Monaco, Montenegro, Netherlands, North Macedonia, Norway, Poland, Portugal, Romania, Russia, Serbia, Slovakia, Slovenia, Spain, Sweden, Switzerland, Ukraine, United Kingdom
* Asia: Bangladesh, Brunei, China, India, Indonesia, Japan, Malaysia, Myanmar, Pakistan, Philippines, Singapore, South Korea, Sri Lanka, Thailand, Vietnam
* Middle East: Bahrain, Israel, Jordan, Kuwait, Lebanon, Oman, Saudi Arabia, Turkey, United Arab Emirates
* Africa and the South Atlantic: Algeria, Botswana, Egypt, Ghana, Kenya, Mauritius, Mozambique, Namibia, Nigeria, Réunion, Saint Helena, Senegal, South Africa, Tanzania, Tunisia, Uganda, Zambia, Zimbabwe
* Oceania: Australia, Cook Islands, Fiji, French Polynesia, Marshall Islands, New Caledonia, New Zealand, Niue, Palau, Papua New Guinea, Samoa, Vanuatu

## Contact & usage

If you are a member of a yacht or boat club who has stumbled on this page and would like to add or remove your club, correct any information, or provide a high quality burgee image for your club, [open an issue](https://github.com/edguy3/yachtclublist/issues/new) or [make a pull request](https://github.com/edguy3/yachtclublist/pulls).

This is open source data, here for anyone's convenience and released under the [MIT License](LICENSE). The MIT License covers the data and code. Burgee images and crests are not covered: they remain the property of their clubs, and any club can ask to have its image removed by opening an issue.
