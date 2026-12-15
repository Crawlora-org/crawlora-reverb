use crawlora_reverb::{Client, ModelReverbSearchResponseDoc, ReverbSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .reverb
        .search(ReverbSearchParams {
            query: Some("Fender Stratocaster".to_owned()),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelReverbSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
