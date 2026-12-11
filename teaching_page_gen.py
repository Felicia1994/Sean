tgt_filename = "teaching_page.html"
with open(tgt_filename, "w") as tgt_file:
    pass

#################### header ####################

header_filename = "header.html"
with open(header_filename, "r") as header_file:
    header_html = header_file.read()

header_html += """
  <div id="content"><br><br><br><br><br></div>

  <section class="services-mf route">
    <div class="container">
      <div class="row">
        <div class="col-sm-12">
          <div class="title-box text-center">
            <h3 class="title-a">
              Teaching
            </h3>
            <div class="line-mf"></div>
          </div>
        </div>
      </div>
      <div id="teaching" class="row">
"""
with open(tgt_filename, "a") as tgt_file:
    tgt_file.write(header_html)

#################### content ####################

teaching_html = ""
for i in range(1):
  class_html = """
        <div class="col-sm-12">
          <div class="service-box">
            <ul>
              <li>
                <p>
                  Spring 2027:
                  <a href="https://catalog.rpi.edu/preview_course.php?catoid=34&coid=91556" target="_blank">
                    PHYS 1200 - Physics II
                  </a>
                </p>
              </li>
              <li>
                <p>
                  Fall 2026:
                  <a href="https://catalog.rpi.edu/preview_course.php?catoid=33&coid=83266" target="_blank">
                    PHYS 4100 - Introductory Quantum Mechanics
                  </a>
                </p>
              </li>
              <li>
                <p>
                  Spring 2026:
                  <a href="https://catalog.rpi.edu/preview_course.php?catoid=33&coid=84193" target="_blank">
                    PHYS 1110 - Physics I
                  </a>
                </p>
              </li>
              <li>
                <p>
                  Fall 2025:
                  <a href="https://catalog.rpi.edu/preview_course.php?catoid=33&coid=83266" target="_blank">
                    PHYS 4100 - Introductory Quantum Mechanics
                  </a>
                </p>
              </li>
              <li>
                <p>
                  Fall 2024:
                  <a href="https://catalog.rpi.edu/preview_course.php?catoid=30&coid=72926" target="_blank">
                    PHYS 1200 - Physics II
                  </a>
                </p>
              </li>
            </ul>
          </div>
        </div>
  """
  teaching_html += class_html

with open(tgt_filename, "a") as tgt_file:
    tgt_file.write(teaching_html)

#################### footer ####################

footer_html = """
      </div>
    </div>
  </section>
"""
footer_filename = "footer.html"
with open(footer_filename, "r") as footer_file:
    footer_html += footer_file.read()

with open(tgt_filename, "a") as tgt_file:
    tgt_file.write(footer_html)
