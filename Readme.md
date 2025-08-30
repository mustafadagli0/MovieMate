# MovieMate

MovieMate is a simple Python project that recommends movies based on your preferred genre and minimum rating. It uses a CSV file containing a list of popular movies with their genres, release years, and ratings.

## Features

- Get movie recommendations by genre and minimum rating.
- Receive sorted lists of movies based on your feedback.
- Explore movies from other genres if you didn’t like the initial recommendation.

## Usage

1. Run `One.py` in your terminal:
    ```sh
    python One.py
    ```
2. Enter your preferred genre (e.g., Drama, Crime, Sci-Fi).
3. Enter your minimum rating (e.g., 8.5).
4. Get a movie recommendation.
5. Provide feedback to see more movies from the same or different genres.

## Files

- `movies.csv`: Contains the movie dataset.
- `One.py`: Main Python script for recommendations.
- `Readme.md`: Project documentation.

## Requirements

- Python 3.x
- pandas (optional, imported but not used in current script)

## Example

```
Which genre do you like? Drama
What should be the minimum score? 8.8
You can watch the movie: The Shawshank Redemption
You can watch the movie: Forrest Gump
Did you like the recommendation? (yes/no) yes
I'am so happy for this feedback.I will sort the all Drama movies for you 
The Shawshank Redemption
Forrest Gump
```

## License

This project is for educational purposes.