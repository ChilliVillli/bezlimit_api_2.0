import asyncio
from aiogram import Router, F
from aiogram.fsm.state import StatesGroup, State
from fake_useragent import UserAgent
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from keyboard import menu, next_step, cancel, categorys, price
from aiogram.fsm.context import FSMContext
from scraping import get_phone_numbers_from_api, stop_event


router = Router()
cgs = {'Бриллиант':'brilliant,brilliant_super',
       'Платина':'platinum,platinum_lite',
       'Золото':'gold',
       'Серебро':'silver,silver_special,silver_special_2',
       'Бронза':'bronze,bronze_vip,bronze AAA',}

class FiltresSearch(StatesGroup):
    categorys = State()
    price = State()
    maska = State()
    hidden = State()


@router.message(CommandStart())
async def comand_start_handler(message: Message):
    await message.answer(f"Привет, {message.from_user.full_name}!\n", reply_markup=menu)


@router.message(Command(commands=["stop"]))
@router.message(F.text.lower() == "отмена поиска")
async def cmd_stop(message: Message, state: FSMContext):
    
    stop_event.set()
    await message.answer('Поиск отменен', reply_markup=menu)
    await state.clear()


@router.message(F.text == 'Приступить к поиску!')
async def start_categorys(message: Message, state: FSMContext):
    await message.answer("Укажите категорию", reply_markup=categorys)
    await state.set_state(FiltresSearch.categorys)


@router.message(FiltresSearch.categorys)
async def input_categorys(message: Message, state: FSMContext):
    if message.text == 'Пропустить':
        await state.update_data(categorys='')
        await state.set_state(FiltresSearch.price)
        await message.answer("Укажите цену для набора базы", reply_markup=price)
    else:
        await state.update_data(categorys=cgs[message.text])
        await state.set_state(FiltresSearch.price)
        await message.answer("Укажите цену для набора базы", reply_markup=price)


@router.message(FiltresSearch.price)
async def input_price(message: Message, state: FSMContext):
    if message.text == 'Пропустить':
        await state.update_data(price='')
        await state.set_state(FiltresSearch.hidden)
        await message.answer("Укажите скрытый параметр поиска! Категорию цены в которой искать номер!", reply_markup=price)
    else:
        await state.update_data(price=message.text)
        await state.set_state(FiltresSearch.hidden)
        await message.answer("Укажите скрытый параметр поиска! Категорию цены в которой искать номер!", reply_markup=price)


@router.message(FiltresSearch.hidden)
async def hidden_price(message: Message, state: FSMContext):
    if message.text == 'Пропустить':
        await state.update_data(hidden='')
        await state.set_state(FiltresSearch.maska)
        await message.answer("Укажите маску", reply_markup=next_step)
    else:
        await state.update_data(hidden=message.text)
        await state.set_state(FiltresSearch.maska)
        await message.answer("Укажите маску", reply_markup=next_step)



@router.message(FiltresSearch.maska)
async def input_maska(message: Message, state: FSMContext):
    if message.text == 'Пропустить':
        await state.update_data(maska='')
    else:
        await state.update_data(maska=message.text)
    
    data_us = await state.get_data()
    await state.clear()
    await message.answer("Приступаю к поиску", reply_markup=cancel)
    asyncio.create_task(get_phone_numbers_from_api(data_us, bot=message.bot, chat_id=message.chat.id))