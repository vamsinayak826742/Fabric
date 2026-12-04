[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
shared #"Product Categories" = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "a45b5a05-c0ba-4c9f-9c79-2d38cea66beb"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "8b100483-0da3-4e9d-98b0-1a56054efdc2"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "Files", ItemKind = "Folder"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[Name = "AdventureWorks Files"]}[Content],
  #"Navigation 4" = #"Navigation 3"{[Name = "AdventureWorks Raw Data"]}[Content],
  #"Navigation 5" = #"Navigation 4"{[Name = "AdventureWorks Product Categories Lookup.csv"]}[Content],
  #"Imported CSV" = Csv.Document(#"Navigation 5", [Delimiter = ",", Columns = 2, QuoteStyle = QuoteStyle.None]),
  #"Promoted headers" = Table.PromoteHeaders(#"Imported CSV", [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"ProductCategoryKey", Int64.Type}, {"CategoryName", type text}})
in
  #"Changed column type";
shared #"Product Subcategories" = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "a45b5a05-c0ba-4c9f-9c79-2d38cea66beb"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "8b100483-0da3-4e9d-98b0-1a56054efdc2"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "Files", ItemKind = "Folder"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[Name = "AdventureWorks Files"]}[Content],
  #"Navigation 4" = #"Navigation 3"{[Name = "AdventureWorks Raw Data"]}[Content],
  #"Navigation 5" = #"Navigation 4"{[Name = "AdventureWorks Product Subcategories Lookup.csv"]}[Content],
  #"Imported CSV" = Csv.Document(#"Navigation 5", [Delimiter = ",", Columns = 3, QuoteStyle = QuoteStyle.None]),
  #"Promoted headers" = Table.PromoteHeaders(#"Imported CSV", [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"ProductSubcategoryKey", Int64.Type}, {"SubcategoryName", type text}, {"ProductCategoryKey", Int64.Type}})
in
  #"Changed column type";
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "Merge_DataDestination", IsNewTarget = true], Settings = [Kind = "Automatic", TypeSettings = [Kind = "Table"]]]}]
shared Merge = let
  Source = Table.NestedJoin(#"Product Subcategories", {"ProductCategoryKey"}, #"Product Categories", {"ProductCategoryKey"}, "Product Categories", JoinKind.LeftOuter),
  #"Expanded Product Categories" = Table.ExpandTableColumn(Source, "Product Categories", {"ProductCategoryKey", "CategoryName"}, {"ProductCategoryKey.1", "CategoryName"})
in
  #"Expanded Product Categories";
shared Merge_DataDestination = let
  Pattern = Lakehouse.Contents([HierarchicalNavigation = true, EnableVorder = true, OutputMetadataRefresh = true, CreateNavigationProperties = false, EnableFolding = false]),
  Navigation_1 = Pattern{[workspaceId = "."]}[Data],
  Navigation_2 = Navigation_1{[lakehouseName = "DF_Lakehouse"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "Merge_DF__Gen2", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
