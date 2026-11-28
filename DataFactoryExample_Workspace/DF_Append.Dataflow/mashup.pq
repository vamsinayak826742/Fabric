[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
shared #"AdventureWorks_Sales_2016 csv" = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "a45b5a05-c0ba-4c9f-9c79-2d38cea66beb"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "8b100483-0da3-4e9d-98b0-1a56054efdc2"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "Files", ItemKind = "Folder"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[Name = "CopyMultipleFiles_parameters"]}[Content],
  #"Navigation 4" = #"Navigation 3"{[Name = "AdventureWorks_Sales_2016.csv"]}[Content],
  #"Imported CSV" = Csv.Document(#"Navigation 4", [Delimiter = ",", Columns = 8, QuoteStyle = QuoteStyle.None]),
  #"Promoted headers" = Table.PromoteHeaders(#"Imported CSV", [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"OrderDate", type date}, {"StockDate", type date}, {"OrderNumber", type text}, {"ProductKey", Int64.Type}, {"CustomerKey", Int64.Type}, {"TerritoryKey", Int64.Type}, {"OrderLineItem", Int64.Type}, {"OrderQuantity", Int64.Type}})
in
  #"Changed column type";
shared #"AdventureWorks_Sales_2017 csv" = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "a45b5a05-c0ba-4c9f-9c79-2d38cea66beb"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "8b100483-0da3-4e9d-98b0-1a56054efdc2"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "Files", ItemKind = "Folder"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[Name = "CopyMultipleFiles_parameters"]}[Content],
  #"Navigation 4" = #"Navigation 3"{[Name = "AdventureWorks_Sales_2017.csv"]}[Content],
  #"Imported CSV" = Csv.Document(#"Navigation 4", [Delimiter = ",", Columns = 8, QuoteStyle = QuoteStyle.None]),
  #"Promoted headers" = Table.PromoteHeaders(#"Imported CSV", [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"OrderDate", type date}, {"StockDate", type date}, {"OrderNumber", type text}, {"ProductKey", Int64.Type}, {"CustomerKey", Int64.Type}, {"TerritoryKey", Int64.Type}, {"OrderLineItem", Int64.Type}, {"OrderQuantity", Int64.Type}})
in
  #"Changed column type";
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "Append_DataDestination", IsNewTarget = true], Settings = [Kind = "Automatic", TypeSettings = [Kind = "Table"]]]}]
shared Append = let
  Source = Table.Combine({#"AdventureWorks_Sales_2016 csv", #"AdventureWorks_Sales_2017 csv"})
in
  Source;
shared Append_DataDestination = let
  Pattern = Lakehouse.Contents([HierarchicalNavigation = true, EnableVorder = true, OutputMetadataRefresh = true, CreateNavigationProperties = false, EnableFolding = false]),
  Navigation_1 = Pattern{[workspaceId = "."]}[Data],
  Navigation_2 = Navigation_1{[lakehouseName = "DF_Lakehouse"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "Append", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
