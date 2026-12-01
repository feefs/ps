mod cli;
mod config;
mod pull;

use cli::{Cli, CliCommands};

use clap::Parser;
use eyre::Result;
use jiff::Timestamp;
use owo_colors::OwoColorize;
use std::process::ExitCode;

fn aoc() -> Result<()> {
    let c = Cli::parse();

    if let Some(CliCommands::Config { set_session }) = c.command {
        if set_session {
            config::write_auth()?;
            println!("{}", "New session token set!".green());
        } else {
            println!("{}", config::auth_path()?.display());
        }
        return Ok(());
    }

    let eastern_datetime = Timestamp::now().in_tz("America/New_York")?;
    let year = c.year.unwrap_or_else(|| i32::from(eastern_datetime.year()));
    let day = c.day.unwrap_or(u32::try_from(eastern_datetime.day())?);

    let auth = config::get_auth()?;
    pull::pull_input(&auth.session, year, day)?;
    println!(
        "{}",
        format!("Successfully pulled input for year {year} day {day}!").green(),
    );

    Ok(())
}

fn main() -> ExitCode {
    match aoc() {
        Ok(()) => ExitCode::SUCCESS,
        Err(error) => {
            eprintln!("{} {error}", "Error:".red());
            ExitCode::FAILURE
        }
    }
}
