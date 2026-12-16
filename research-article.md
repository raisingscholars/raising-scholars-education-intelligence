# Gender Disparities in Primary Education Access in Zambia: What Historical Education Data Tells Us About the Decisions We Must Make Today (1972–2017)

**An independent, practitioner-led education data research project**

**Author:** Elliot K. Ngosa
**Geographical focus:** Zambia
**Period analysed:** 1972–2017
**Historical observations:** 29
**Data source:** UNESCO Institute for Statistics (UIS) Data Browser
**Date of data extraction:** 12 December 2026

---

## Abstract

Equitable access to education remains fundamental to inclusive development, social justice and the realisation of every child's potential. Yet gender differences in educational participation continue to raise important questions about who accesses education, who remains excluded and how education systems respond to inequality.

This independent research-based project examines historical gender disparities in primary education access in Zambia using 29 available observations of female and male out-of-school rates covering the period 1972–2017. Drawing on publicly available data downloaded directly from the UNESCO Institute for Statistics (UIS) Data Browser, the study applies data preparation, descriptive analysis and interactive visualisation to explore differences in educational participation over time.

Across the observations analysed, the average female out-of-school rate was 21.21%, compared with 17.42% for males, representing an average difference of 3.80 percentage points in the direction of higher female out-of-school rates. The analysis further identifies variation in the direction and magnitude of gender disparities across the available reporting years.

The project translates these historical indicators into an interactive dashboard intended to support accessible interpretation, further research and evidence-informed education dialogue.

Beyond documenting historical differences, the research raises a broader development question: what can historical patterns of educational inequality tell us about the investments, institutional responses and research priorities required today?

The findings do not establish the causes of gender disparities or demonstrate that the same patterns persist in current education conditions. Rather, they provide a historical reference point against which contemporary evidence can be examined and future education interventions assessed.

**Keywords:** Zambia; gender disparities; primary education; out-of-school rates; education equity; education data analytics; UNESCO Institute for Statistics; evidence-informed policy; sustainable development.

---

## 1. Introduction: Understanding educational inequality beyond the classroom

Education is more than an institutional process through which children acquire knowledge and skills. It is a foundation for opportunity, participation, social mobility and human development. When children are excluded from education or experience unequal opportunities to participate, the consequences extend beyond individual learners to families, communities and national development.

Gender disparities in education therefore deserve sustained attention. Differences in educational participation between girls and boys raise important questions about the accessibility, inclusiveness and responsiveness of education systems.

My interest in this subject is informed by professional experience in classroom teaching, school support and curriculum implementation. Through monitoring and facilitation of the Competency-Based Curriculum (CBC), particularly in rural primary and secondary school settings, I have encountered the practical realities that education professionals must consider when discussing equitable participation and learning opportunities.

These experiences reinforced my conviction that educational inequality must be understood through both professional observation and reliable evidence.

This research project emerged from that conviction. Developed independently during a period of leave from PEAS, it provided an opportunity to connect my experience in education with my developing competencies in data analytics, research and digital visualisation.

The project uses publicly available UNESCO education statistics. It does not use PEAS internal datasets, school-level records, monitoring reports or confidential organisational information. It is an independent exploration of a national education issue, not a PEAS institutional study or organisational position.

The central research question is:

**How have gender disparities in primary education access in Zambia evolved across the available historical observations, and what considerations emerge for education planning, research and policy investment today?**

The intention is not simply to describe historical statistics. It is to use those statistics to stimulate a more informed discussion about educational equity, the persistence of structural challenges and the importance of sustained investment in education systems.

## 2. Research context: Why gender disparities matter

Access to education is a critical dimension of educational equity. However, national enrolment figures alone may not reveal differences experienced by particular groups of learners. Disaggregating education indicators by sex can help identify whether girls and boys experience different patterns of participation and exclusion.

The out-of-school rate is particularly relevant. It provides an indication of the proportion of children of the official age for a given education level who are not enrolled in education. It should not be confused with a dropout rate, since it also captures children who may never have enrolled.

Examining this indicator over time allows researchers to identify historical patterns, changes in the direction of disparities and differences in the relative educational participation of girls and boys.

For Zambia, such analysis offers an opportunity to reflect on the historical dimensions of gender inequality in primary education access.

It also raises a fundamental question for development institutions: when historical education indicators repeatedly reveal unequal participation, how should that evidence inform the design, targeting and monitoring of present-day investments?

Understanding the historical record is therefore not an exercise in looking backwards for its own sake. It is part of developing the evidence base required to make better decisions about the future.

## 3. Data source, research independence and methodology

### 3.1 Data source and acknowledgement

The dataset used in this research was downloaded directly from the **UNESCO Institute for Statistics (UIS) Data Browser on 12 December 2026**.

The selected data comprises publicly available historical education indicators for Zambia, focusing on female and male primary education out-of-school rates.

**Data source:** UNESCO Institute for Statistics (UIS), UIS Data Browser
**Website:** [https://databrowser.uis.unesco.org/](https://databrowser.uis.unesco.org/)
**Date of extraction:** 12 December 2026
**Country:** Zambia
**Period covered by the selected dataset:** 1972–2017

The UIS is UNESCO's statistical agency and an important international source of education statistics. Its publicly accessible data resources enable researchers, policymakers, education practitioners and development professionals to explore and examine education indicators.

I gratefully acknowledge the UNESCO Institute for Statistics for making these resources available. Open access to credible international education statistics creates valuable opportunities for independent research, professional learning and evidence-informed dialogue.

It allows professionals beyond formal research institutions to engage with important development questions, examine patterns within their own national contexts and contribute to wider conversations about education equity.

### 3.2 Research independence and professional responsibility

This project was developed independently during a period of leave from PEAS. It does not use PEAS internal datasets, school-level records, monitoring reports, programme information or confidential organisational material.

It was neither commissioned by nor conducted on behalf of PEAS and should not be interpreted as representing the organisation's institutional position.

Maintaining this distinction is important. Independent professional research requires transparency about data sources, institutional relationships and analytical responsibilities.

Using publicly available UIS data provides an appropriate basis for examining the selected national indicators without drawing on the internal information of an employer.

The analysis and interpretations presented are the author's own and do not constitute an official position or endorsement by UNESCO or PEAS.

### 3.3 Analytical approach

The project followed a structured analytical process:

1. **Data acquisition:** Selecting and downloading the relevant Zambia education indicators directly from the UIS Data Browser.
2. **Data preparation:** Reviewing the dataset, organising the available observations and preparing the relevant variables for analysis.
3. **Descriptive analysis:** Examining female and male out-of-school rates and calculating the difference between them.
4. **Gender-gap calculation:** Calculating the gender gap as the female out-of-school rate minus the male out-of-school rate.
5. **Classification:** Categorising observations according to the direction and size of the calculated gender gap.
6. **Data visualisation:** Developing an interactive dashboard using Python, Pandas, Plotly and Streamlit.
7. **Interpretation:** Translating the observed patterns into considerations for education planning, further research and policy discussion.

A positive gender gap indicates a higher female out-of-school rate, while a negative gap indicates a higher male out-of-school rate.

For this project, a project-defined tolerance of ±0.5 percentage points was adopted to identify approximate gender parity. This is an analytical convention used for the dashboard, not an official UIS classification or universal policy threshold.

The analysis covers 29 available historical reporting-year observations between 1972 and 2017. These observations do not constitute a continuous annual series; gaps exist between reporting years. The findings are therefore interpreted as patterns within the available historical records rather than a complete year-by-year account.

## 4. Findings: What does the historical data reveal?

### 4.1 Average out-of-school rates by sex

Across the 29 observations analysed, the average female out-of-school rate was **21.21%**, compared with **17.42%** for males.

This represents an average difference of **3.80 percentage points**, with the female rate higher.

The result indicates that, across the available observations, girls experienced a higher average out-of-school rate than boys.

This is an important historical finding for discussions about educational equity, particularly because access to education is closely connected to wider opportunities for participation, progression and development.

These averages are arithmetic averages of the available reporting-year observations. They are not population-weighted estimates across the entire period and should not be interpreted as current out-of-school rates in Zambia.

### 4.2 Distribution of gender-disparity classifications

Using the project's ±0.5 percentage-point classification threshold, the 29 observations were distributed as follows:

| Classification            | Observations |    Share |
| ------------------------- | -----------: | -------: |
| Female disadvantage       |           22 |    75.9% |
| Approximate gender parity |            4 |    13.8% |
| Male disadvantage         |            3 |    10.3% |
| **Total**                 |       **29** | **100%** |

The distribution shows that female disadvantage was the most frequently observed pattern in the selected historical records.

However, the observations showing approximate parity and male disadvantage are also important. They demonstrate that the direction and magnitude of gender disparities were not entirely uniform across the period.

This variation matters for education research. It cautions against treating gender inequality as a fixed or identical experience across every reporting year and reinforces the need for context-specific analysis.

**Figure 1. Distribution of gender-disparity classifications across the 29 historical observations.** The classifications use a project-defined threshold of ±0.5 percentage points.

### 4.3 Understanding the historical trend

The historical trend visualisation allows users to examine changes in the difference between female and male out-of-school rates across the available reporting years.

The overall average indicates higher female out-of-school rates. However, variation across observations suggests that the historical experience was not entirely uniform.

A single average can summarise a broad pattern, but it can also conceal changes in direction, periods of improvement and periods in which disparities may have widened or narrowed.

For this reason, the dashboard allows users to explore the individual reporting-year observations rather than relying exclusively on aggregate figures.

The analysis does not establish the causes of these changes. Explaining why particular disparities occurred would require additional evidence, potentially including household survey information, school-level data, geographical disaggregation, education financing, teacher deployment, household socioeconomic conditions and policy histories.

### 4.4 The significance of historical patterns

One of the most important contributions of historical analysis is its ability to establish a reference point for understanding long-term education challenges.

The repeated occurrence of female disadvantage across the selected observations raises questions that extend beyond the statistical findings themselves.

What conditions contributed to these differences? Which interventions were implemented? Where did progress occur? Which communities experienced improvements, and which may have remained underserved? What lessons can be drawn for contemporary education planning?

The historical data cannot independently answer these questions. It does, however, establish a basis for asking them systematically.

The findings should therefore be treated as a starting point for further investigation into the extent to which historical inequalities have been addressed and whether similar patterns remain visible in more recent evidence.

## 5. Beyond the numbers: The human dimension of educational inequality

For an education practitioner, gender disparity is not simply a difference between two percentages. It raises questions about which children participate, which children remain excluded and what conditions shape their educational journeys.

My professional experience supporting schools and facilitating CBC monitoring in rural communities has made these questions particularly significant.

In rural primary and secondary school settings, the realities of teaching, learning and school improvement have reinforced the importance of understanding the circumstances that influence children's educational opportunities.

These professional encounters have strengthened my conviction that education data must be interpreted with sensitivity to the human circumstances behind the indicators.

A national statistical pattern cannot, on its own, explain the experience of a girl or boy in a particular community. Nor can a national average adequately describe the differences between rural and urban schools, households or regions.

The present analysis does not claim to measure those local experiences. Its contribution is to provide a historical national perspective that can help frame further questions for school-level research, disaggregated analysis and education policy discussions.

Behind every education indicator are children, families, teachers and communities whose experiences deserve to be understood.

Data becomes meaningful when it helps institutions ask better questions about those experiences and consider how education systems can respond.

## 6. From historical evidence to present-day education investment

The findings of this project have significance beyond documenting historical gender disparities. They raise a broader question about the relationship between historical evidence, contemporary education priorities and sustained investment.

When inequalities appear repeatedly across historical observations, they should prompt more than retrospective analysis. They should encourage education institutions, governments, development partners and researchers to investigate whether the underlying challenges have been adequately addressed, what progress has been made and where further investment is required.

History does not automatically tell us the conditions children experience today. The dataset ends in 2017 and cannot establish whether the same disparities persist in 2026. However, it provides an important historical reference point against which contemporary evidence can be examined.

If similar disparities remain evident in current statistics, they should inform targeted investment in the systems and interventions that support equitable access, participation, retention and learning.

Several areas deserve consideration.

### 6.1 Strengthening rural education infrastructure and access

Rural education planning should consider the physical and geographical conditions that influence children's ability to access and participate in education.

Investment in safe learning environments, appropriate school facilities, sanitation, water, reliable infrastructure and accessible school locations can form part of a broader strategy to address barriers to participation.

The specific needs of girls and boys should be identified through local evidence rather than assumed from national averages.

### 6.2 Supporting teacher availability and instructional quality

Equitable access must be accompanied by the conditions necessary for meaningful learning.

Teacher availability, deployment, professional development and instructional support are important considerations for education systems, particularly in underserved communities.

Investment in teacher development and school-level instructional leadership can strengthen the capacity of schools to respond to diverse learner needs and improve the quality of educational experiences.

### 6.3 Addressing barriers affecting girls' participation

Where contemporary evidence identifies disadvantages affecting girls, education programmes should investigate the particular barriers involved.

These may include household economic pressures, distance to school, safety, sanitation, social expectations and other contextual factors.

Interventions should be informed by local research and designed with communities, schools and relevant stakeholders.

### 6.4 Strengthening education data systems and accountability

Investment in education data systems is essential for understanding whether progress is occurring and whether interventions are reaching the intended learners.

Reliable, timely and disaggregated data can help institutions identify emerging inequalities, monitor participation and retention, assess programme effectiveness and strengthen accountability.

Historical datasets are valuable, but they should be complemented by contemporary evidence that reflects current education conditions.

### 6.5 Connecting access with retention and learning outcomes

Getting children into school is an essential first step, but equitable education requires more.

Education systems must also consider attendance, progression, retention, completion and learning outcomes.

The objective should be to create conditions in which girls and boys can participate meaningfully, learn and progress through the education system.

The central argument is that historical inequalities should not become familiar features of national statistics simply because they have appeared repeatedly over time.

Persistent patterns deserve sustained attention, institutional commitment and measurable responses.

## 7. Interactive dashboard: Making education evidence accessible

An important component of this project is the development of an interactive dashboard that translates the selected historical indicators into accessible visual information.

The dashboard was developed using Python, Pandas, Plotly and Streamlit.

It includes:

- A year-range filter for exploring the available reporting period.
- Summary indicators showing average female and male out-of-school rates and the average gender gap.
- A historical gender-disparity trend visualisation.
- A classification chart showing the distribution of disparity categories.
- An interactive data table.
- A downloadable filtered dataset.
- An Education Policy Insights section that translates the selected indicators into considerations for education planning and discussion.

The dashboard is intended as an exploratory and communication tool. It does not replace the original UIS data, formal statistical analysis or the need to examine indicator metadata and limitations.

**Explore the research and interactive dashboard:**

**Live dashboard:**
[https://zambia-education-intelligence.streamlit.app/](https://zambia-education-intelligence.streamlit.app/)

**GitHub repository and technical documentation:**
[https://github.com/raisingscholars/raising-scholars-education-intelligence](https://github.com/raisingscholars/raising-scholars-education-intelligence)

**Full project case study:**
[https://github.com/raisingscholars/raising-scholars-education-intelligence/blob/main/case-study.md](https://github.com/raisingscholars/raising-scholars-education-intelligence/blob/main/case-study.md)

Researchers, education practitioners, development professionals, consultants and policy institutions are invited to explore the dashboard, review the project documentation and engage with the analytical approach.

## 8. Limitations and considerations for interpretation

The findings should be considered in light of several limitations.

**Historical coverage:** The analysis covers 29 available observations between 1972 and 2017. It is not a continuous annual series, and gaps between reporting years limit the extent to which uninterrupted trends can be inferred.

**Historical rather than current conditions:** The latest observation in the selected dataset is from 2017. The findings should not be interpreted as a description of current education access or the present scale of gender disparities in Zambia.

**Descriptive rather than causal analysis:** The project identifies patterns and differences in the available indicators. It does not establish why these differences occurred or demonstrate causal relationships between gender and particular social, economic or institutional factors.

**National-level interpretation:** The selected dataset does not provide the rural, urban, provincial or school-level disaggregation required to explain differences between communities or individual schools. Professional observations from rural school settings provide context for the research motivation, not additional empirical findings from this dataset.

**Classification threshold:** The ±0.5 percentage-point threshold used to classify approximate parity is a project-defined analytical choice. Different thresholds may produce a different distribution of categories.

**Data revisions and metadata:** UIS databases may be updated or revised. The extraction date is therefore included to identify the data snapshot used. Readers undertaking further analysis should consult the original UIS Data Browser and relevant indicator metadata.

These limitations do not diminish the value of the exercise. They clarify what the analysis can reasonably contribute and identify where additional research is needed.

## 9. Conclusion: History must inform today's education decisions

The historical observations analysed in this project reveal a recurring pattern of gender disparity in primary education access in Zambia.

Across the 29 available reporting-year observations between 1972 and 2017, female out-of-school rates were higher than male rates on average. Female disadvantage was also the most frequently observed classification in the dataset.

These findings deserve attention beyond their historical significance.

When inequalities appear repeatedly across a long historical period, they should prompt more than retrospective analysis. They should encourage education institutions, governments, development partners and research organisations to examine whether the underlying challenges have been adequately addressed, what progress has been made and where further investment is required.

The historical record cannot independently establish that the same disparities persist today. That requires updated evidence. However, it provides a valuable reference point against which contemporary education statistics and programme outcomes can be examined.

If similar disparities remain evident in current data, they should inform targeted investment in the systems and interventions that support equitable access, participation, retention and learning.

For researchers and think tanks, this creates an opportunity to connect historical trends with contemporary evidence. For international organisations and development partners, it reinforces the importance of sustained investment, robust monitoring and interventions informed by the realities of underserved communities. For education practitioners and policymakers, it highlights the need to translate evidence into practical improvements in the conditions under which children access and experience education.

The wider contribution of this project is also methodological and professional. It demonstrates how publicly available international education statistics can be transformed through data preparation, descriptive analysis and interactive visualisation into an accessible resource for research and policy dialogue.

Developed independently during a period of leave from PEAS, this project brings together practical education experience and developing data analytics competencies. It reflects a broader conviction that education professionals should be equipped not only to understand the realities of schools, but also to interrogate evidence, communicate findings and contribute meaningfully to discussions about education system improvement.

I gratefully acknowledge the UNESCO Institute for Statistics for making these education data resources publicly accessible. Open statistical resources allow professionals beyond formal research institutions to interrogate important development questions, contribute independent analysis and strengthen evidence-informed dialogue.

Ultimately, the purpose of looking backwards is not to remain in the past. It is to understand the patterns that shaped educational opportunity, identify what may remain unresolved and make better decisions about the future.

**History should inform today's decisions. And where historical inequalities remain evident in contemporary evidence, they should strengthen the case for investment, accountability and sustained action so that future generations of children are not left confronting the same barriers.**

---

## Acknowledgement

I gratefully acknowledge the **UNESCO Institute for Statistics (UIS)** for its work in making education statistics and supporting metadata publicly accessible.

The availability of these resources provides an invaluable foundation for independent research, professional learning and evidence-informed dialogue.

Open access to credible education data enables practitioners, researchers, consultants and institutions to examine educational challenges beyond their immediate organisational settings. This project is one example of how publicly available data can be transformed into accessible analytical insights and contribute to wider conversations about educational equity and inclusion.

The author is responsible for the analysis and interpretations presented in this article. The work does not imply UIS review, approval or endorsement.

## Data citation

UNESCO Institute for Statistics (UIS), UIS Data Browser. [https://databrowser.uis.unesco.org/](https://databrowser.uis.unesco.org/). Data downloaded on 12 December 2026.

Readers should consult the original UIS source, indicator metadata and applicable terms of use when reproducing or adapting the data.

## About the author

**Elliot K. Ngosa** is an education professional whose experience spans classroom teaching, education programme management & support, teacher development, curriculum implementation and school improvement.

His professional interests include education equity, evidence-informed planning, education data analytics and the use of digital tools to make educational information more accessible.

This independent research project reflects his interest in connecting practical education experience with data analysis and research to contribute to wider discussions on education access, equity and system strengthening.
