// Nucleardustry - fantasia industrial com uma linha energética fictícia.
// O Nucleário é um recurso inventado para a progressão do mod.

print("[Nucleardustry] Carregando conteúdo...");

// Recursos
const nucleario = Item("nucleario");
nucleario.color = Color.valueOf("8DDF68");
nucleario.hardness = 4;
nucleario.cost = 1.7;

const celulaNucleario = Item("celula-nucleario");
celulaNucleario.color = Color.valueOf("A7F5B5");
celulaNucleario.cost = 2.4;

// Veio de minério: as três variantes são fornecidas em sprites/blocks.
const oreNucleario = extend(OreBlock, "ore-nucleario", {
    itemDrop: nucleario,
    variants: 3,
    oreDefault: true,
    oreThreshold: 0.90,
    oreScale: 27.6
});

// Refinaria: transforma o minério fictício em uma célula energética.
const refinery = extend(GenericCrafter, "nucleario-refinery", {});
refinery.size = 2;
refinery.health = 260;
refinery.craftTime = 105;
refinery.outputItem = new ItemStack(celulaNucleario, 1);
refinery.itemCapacity = 20;
refinery.hasItems = true;
refinery.hasPower = true;
refinery.consumeItems(ItemStack.with(nucleario, 2, Items.silicon, 1));
refinery.consumePower(1.4);
refinery.requirements(Category.crafting, ItemStack.with(
    Items.copper, 90,
    Items.graphite, 45,
    Items.silicon, 65,
    Items.titanium, 35
));

// Reator: consome células e entrega energia contínua de alto nível.
const reactor = extend(ConsumeGenerator, "nucleario-reactor", {});
reactor.size = 3;
reactor.health = 900;
reactor.powerProduction = 9.0;
reactor.itemDuration = 60 * 18;
reactor.itemCapacity = 6;
reactor.hasItems = true;
reactor.baseExplosiveness = 0;
reactor.explosionDamage = 0;
reactor.explosionFireballs = 0;
reactor.explosionBreaksProps = false;
reactor.explosionScorchSize = 0;
reactor.consumeItem(celulaNucleario);
reactor.requirements(Category.power, ItemStack.with(
    Items.titanium, 140,
    Items.silicon, 100,
    Items.graphite, 80,
    Items.metaglass, 50,
    Items.surgeAlloy, 40
));

print("[Nucleardustry] Nucleário, refinaria e reator registrados.");
