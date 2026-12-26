# News coverage of Taylor Swift

How did the tone of coverage vary by topic? Our McGill COMP 370 team collected articles through GNews and NewsAPI, developed topic categories through open coding, and annotated 500 articles for topic and sentiment.

![Sentiment shares for seven topics, ordered by the share of positive stories](report/Graphs/sentiment_by_topic.png)

**60 of 72 achievement stories were positive**, while 47 of 68 gossip stories were neutral. Controversy was the only topic with a negative majority (22 of 35). Each bar shows percentages within a topic so that topics with different article counts can be compared. These results describe the annotated sample.

[Course report](report/final_project_report.pdf) · [Annotated data](data/annotated_swift_data.json) · [Chart code](scripts/plot_swift.py)

Run `python3 scripts/plot_swift.py` with Matplotlib installed to rebuild the chart from the saved annotations.

## Getting Taylor Swift Data from GNews and NewsAPI
- Install the gnews package : ```pip3 install gnews```
- Generate the Taylor Swift data : Run the ```data_unifier.py``` file

## Split Data CLI Tool
**How to use**: python ./scripts/split_data.py --help

### Scripts Used To Generate Splits
- python ./scripts/split_data.py ./data/unified_swift_data.json ./data --splits 200,300 --names swift_data_coding_split,swift_data_annotation_split
- python ./scripts/split_data.py ./data/swift_data_coding_split.json ./data/coding --splits 50,50,50,50
- python ./scripts/split_data.py ./data/swift_data_annotation_split.json ./data/annotation --splits 75,75,75,75

## Annotation Helper CLI Tool
**How to use**: python ./scripts/annotation_helper.py --help