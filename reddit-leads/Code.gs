function doPost(e) {
  const sheet = SpreadsheetApp.getActiveSheet();
  
  // Parse the incoming JSON data
  var data;
  try {
    data = JSON.parse(e.postData.contents);
  } catch (err) {
    return ContentService.createTextOutput("Error parsing JSON");
  }

  // Append the row to the sheet
  // Structure: Timestamp | Title | Body | URL | User | Subreddit | Intent | Confidence | Reason
  sheet.appendRow([
    new Date().toLocaleString(),
    data.title,
    data.body,
    data.url,
    data.username,
    data.subreddit,
    data.intent,
    data.confidence,
    data.reason
  ]);

  return ContentService.createTextOutput("OK");
}
