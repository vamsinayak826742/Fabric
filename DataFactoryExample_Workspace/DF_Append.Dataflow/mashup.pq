[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
shared Sales2020 = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "a45b5a05-c0ba-4c9f-9c79-2d38cea66beb"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "8b100483-0da3-4e9d-98b0-1a56054efdc2"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "Files", ItemKind = "Folder"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[Name = "AdventureWorks Files"]}[Content],
  #"Navigation 4" = #"Navigation 3"{[Name = "AdventureWorks Raw Data"]}[Content],
  #"Navigation 5" = #"Navigation 4"{[Name = "AdventureWorks Sales Data 2020.csv"]}[Content],
  #"Imported CSV" = Csv.Document(#"Navigation 5", [Delimiter = ",", Columns = 8, QuoteStyle = QuoteStyle.None]),
  #"Promoted headers" = Table.PromoteHeaders(#"Imported CSV", [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"OrderDate", type date}, {"StockDate", type date}, {"OrderNumber", type text}, {"ProductKey", Int64.Type}, {"CustomerKey", Int64.Type}, {"TerritoryKey", Int64.Type}, {"OrderLineItem", Int64.Type}, {"OrderQuantity", Int64.Type}})
in
  #"Changed column type";
shared Sales2021 = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "a45b5a05-c0ba-4c9f-9c79-2d38cea66beb"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "8b100483-0da3-4e9d-98b0-1a56054efdc2"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "Files", ItemKind = "Folder"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[Name = "AdventureWorks Files"]}[Content],
  #"Navigation 4" = #"Navigation 3"{[Name = "AdventureWorks Raw Data"]}[Content],
  #"Navigation 5" = #"Navigation 4"{[Name = "AdventureWorks Sales Data 2021.csv"]}[Content],
  #"Imported CSV" = Csv.Document(#"Navigation 5", [Delimiter = ",", Columns = 8, QuoteStyle = QuoteStyle.None]),
  #"Promoted headers" = Table.PromoteHeaders(#"Imported CSV", [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"OrderDate", type date}, {"StockDate", type date}, {"OrderNumber", type text}, {"ProductKey", Int64.Type}, {"CustomerKey", Int64.Type}, {"TerritoryKey", Int64.Type}, {"OrderLineItem", Int64.Type}, {"OrderQuantity", Int64.Type}})
in
  #"Changed column type";
shared Sales2022 = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "a45b5a05-c0ba-4c9f-9c79-2d38cea66beb"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "8b100483-0da3-4e9d-98b0-1a56054efdc2"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "Files", ItemKind = "Folder"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[Name = "AdventureWorks Files"]}[Content],
  #"Navigation 4" = #"Navigation 3"{[Name = "AdventureWorks Raw Data"]}[Content],
  #"Navigation 5" = #"Navigation 4"{[Name = "AdventureWorks Sales Data 2022.csv"]}[Content],
  #"Imported CSV" = Csv.Document(#"Navigation 5", [Delimiter = ",", Columns = 8, QuoteStyle = QuoteStyle.None]),
  #"Promoted headers" = Table.PromoteHeaders(#"Imported CSV", [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"OrderDate", type date}, {"StockDate", type date}, {"OrderNumber", type text}, {"ProductKey", Int64.Type}, {"CustomerKey", Int64.Type}, {"TerritoryKey", Int64.Type}, {"OrderLineItem", Int64.Type}, {"OrderQuantity", Int64.Type}})
in
  #"Changed column type";
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "Append_DataDestination", IsNewTarget = true], Settings = [Kind = "Automatic", TypeSettings = [Kind = "Table"]]]}]
shared Append = let
  Source = Table.Combine({Sales2020, Sales2021, Sales2022})
in
  Source;
shared Append_DataDestination = let
  Pattern = Lakehouse.Contents([HierarchicalNavigation = true, EnableVorder = true, OutputMetadataRefresh = true, CreateNavigationProperties = false, EnableFolding = false]),
  Navigation_1 = Pattern{[workspaceId = "."]}[Data],
  Navigation_2 = Navigation_1{[lakehouseName = "DF_Lakehouse"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "Append_DF_Gen2", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
