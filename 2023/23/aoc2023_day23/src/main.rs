use std::fs;
use std::time::Instant;

use array2d::Array2D;

fn dfs(is_wall: &mut Array2D<bool>, pos: (usize, usize)) -> Option<u32> {
    if pos.0 == is_wall.num_columns() - 1 {
        Some(0)
    } else {
        [
            (pos.0 - 1, pos.1),
            (pos.0 + 1, pos.1),
            (pos.0, pos.1 - 1),
            (pos.0, pos.1 + 1),
        ]
        .into_iter()
        .filter_map(|new_pos| {
            if is_wall[new_pos] {
                None
            } else {
                is_wall[new_pos] = true;
                let count = dfs(is_wall, new_pos).map(|c| c + 1);
                is_wall[new_pos] = false;
                count
            }
        })
        .max()
    }
}

fn main() {
    // let file_name = "test.txt";
    let file_name = "input.txt";

    let mut is_wall = Array2D::from_rows(
        &fs::read_to_string(
            std::env::current_dir()
                .unwrap()
                .parent()
                .unwrap()
                .join(file_name),
        )
        .unwrap()
        .split('\n')
        .map(|line| line.chars().map(|c| c == '#').collect::<Vec<_>>())
        .collect::<Vec<_>>(),
    )
    .unwrap();
    is_wall[(0, 1)] = true;

    let start = Instant::now();
    let count = dfs(&mut is_wall, (1, 1)).unwrap() + 1;
    println!("time: {:?}", start.elapsed());
    println!("count: {:?}", count);
}
