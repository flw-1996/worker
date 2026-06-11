import React from "react";
import PropTypes from "prop-types";
import { Wizard } from "@eds/vanilla";
import { useEffect } from "react";
import { uniqueId } from "lodash";

function Steps(props) {
  const id = uniqueId();
  useEffect(() => {
    const wizards = document.querySelectorAll(`.wizard_${id}`);

    if (wizards) {
      setTimeout(() => {
        Array.from(wizards).forEach((wizardDOM) => {
          const wizard = new Wizard(wizardDOM);
          wizard.init();
        });
      }, 1000);
    }
  }, []);

  return (
    <div class={`wizard_${id}`}>
      <div class="wizard-steps hidden">
        <div class="arrow left">
          <i class="icon icon-arrow-left"></i>
        </div>

        <div class="steps">
          <div class="step current">
            <div class="prevbar"></div>
            <div class="nextbar"></div>
            <div class="sphere"></div>
            <div class="description">1. First step title</div>
          </div>

          <div class="step">
            <div class="prevbar"></div>
            <div class="nextbar"></div>
            <div class="sphere"></div>
            <div class="description">2. Second step title</div>
          </div>

          <div class="step">
            <div class="prevbar"></div>
            <div class="nextbar"></div>
            <div class="sphere"></div>
            <div class="description">3. Third step title</div>
          </div>

          <div class="step">
            <div class="prevbar"></div>
            <div class="nextbar"></div>
            <div class="sphere"></div>
            <div class="description">4. Fourth step title</div>
          </div>

          <div class="step">
            <div class="prevbar"></div>
            <div class="nextbar"></div>
            <div class="sphere"></div>
            <div class="description">5. Summary</div>
          </div>
        </div>

        <div class="arrow right visible">
          <i class="icon icon-arrow-right"></i>
        </div>
      </div>

      <div class="wizard-content">
        <div class="content">
          <div class="title">First step title</div>
          <div class="subtitle">
            Step
            <span class="current">1</span>
            of
            <span class="total">5</span>
          </div>

          <div class="row">
            <div class="column sm-12 md-6 lg-4">
              <p>
                <label for="wizard-name-field">Name</label>
                <input
                  tabindex="1"
                  id="wizard-name-field"
                  type="text"
                  placeholder={t('inputTip')}
                />
              </p>
              <p>
                <label for="wizard-job-title">Job title</label>
                <input
                  tabindex="3"
                  id="wizard-job-title"
                  type="text"
                  placeholder={t('inputTip')}
                />
              </p>
            </div>

            <div class="column sm-12  md-6 lg-4">
              <p>
                <label for="wizard-last-name">Last name</label>
                <input
                  tabindex="2"
                  id="wizard-last-name"
                  type="text"
                  placeholder={t('inputTip')}
                />
              </p>
            </div>

            <div class="notes column sm-12 lg-4">
              <p>Notes</p>
              <p>
                Lorem ipsum dolor sit amet, consectetur adipisicing elit, sed do
                eiusmod tempor incididunt ut labore et dolore magna aliqua.
              </p>
            </div>
          </div>
        </div>

        <div class="content hidden">
          <div class="title">Second step title</div>
          <div class="subtitle">
            Step
            <span class="current">2</span>
            of
            <span class="total">5</span>
          </div>

          <div class="row">
            <div class="column sm-12 md-6 lg-4">
              <p>Column Left</p>
            </div>

            <div class="column sm-12  md-6 lg-4">
              <p>Column Right</p>
            </div>

            <div class="notes column sm-12 lg-4">
              <p>Notes</p>
            </div>
          </div>
        </div>

        <div class="content hidden">
          <div class="title">Third step title</div>
          <div class="subtitle">
            Step
            <span class="current">3</span>
            of
            <span class="total">5</span>
          </div>

          <div class="row">
            <div class="column sm-12 md-6 lg-4">
              <p>Column Left</p>
            </div>

            <div class="column sm-12  md-6 lg-4">
              <p>Column Right</p>
            </div>

            <div class="notes column sm-12 lg-4">
              <p>Notes</p>
            </div>
          </div>
        </div>

        <div class="content hidden">
          <div class="title">Fourth step title</div>
          <div class="subtitle">
            Step
            <span class="current">4</span>
            of
            <span class="total">5</span>
          </div>

          <div class="row">
            <div class="column sm-12 md-6 lg-4">
              <p>Column Left</p>
            </div>

            <div class="column sm-12  md-6 lg-4">
              <p>Column Right</p>
            </div>

            <div class="notes column sm-12 lg-4">
              <p>Notes</p>
            </div>
          </div>
        </div>

        <div class="content hidden">
          <div class="title">Summary</div>
          <div class="subtitle">
            Step
            <span class="current">5</span>
            of
            <span class="total">5</span>
          </div>

          <div class="row">
            <div class="column sm-12 md-6 lg-4">
              <p>Column Left</p>
            </div>

            <div class="column sm-12  md-6 lg-4">
              <p>Column Right</p>
            </div>

            <div class="notes column sm-12 lg-4">
              <p>Notes</p>
            </div>
          </div>
        </div>
      </div>

      <div class="wizard-footer">
        <div class="item">
          <button class="btn">Cancel</button>
        </div>

        <div class="item">
          <button class="btn wizard-previous">
            <i class="icon icon-arrow-left"></i>
            <span class="term">Previous</span>
          </button>
          <button class="btn primary wizard-next">
            <span class="term">Next</span>
            <i class="icon icon-arrow-right"></i>
          </button>
          <button class="btn primary wizard-finish">Finish</button>
          <button class="btn primary wizard-finished" disabled>
            Finished
          </button>
        </div>
      </div>
    </div>
  );
}

Steps.propTypes = {};

export default Steps;
