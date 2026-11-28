from graphics.Entity import Entity
import Config


class CollisionHandler:
    def __init__(self, width: int = Config.WINDOW_WIDTH, height: int = Config.WINDOW_HEIGHT):
        self.width = width
        self.height = height

    def update(self, entities: list[Entity], dt: float) -> None:
        moving = [ent for ent in entities if not ent.is_static]
        static = [ent for ent in entities if ent.is_static]

        # 1. Física y bordes solo para entidades que se mueven
        for ent in moving:
            ent.update(dt, drag=Config.DRAG)
            ent.check_collider_window(self.width, self.height)

        # 2. Colisiones entre carros (móvil vs móvil)
        for i in range(len(moving)):
            for j in range(i + 1, len(moving)):
                if moving[i].is_colliding_with_other_entity(moving[j]):
                    moving[i].resolve_collision_with_other_entity(
                        moving[j], coef_impact=Config.COEF_IMPACT
                    )

        # 3. Colisiones de carros contra muros (móvil vs estático)
        for car in moving:
            for wall in static:
                if car.is_colliding_with_other_entity(wall):
                    car.resolve_collision_with_other_entity(
                        wall, coef_impact=Config.COEF_IMPACT
                    )