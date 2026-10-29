// SPDX-License-Identifier: MIT
pragma solidity >=0.8.0;

/// @title            Decompiled Contract
/// @author           Jonathan Becker <jonathan@jbecker.dev>
/// @custom:version   heimdall-rs v0.9.2
///
/// @notice           This contract was decompiled using the heimdall-rs decompiler.
///                     It was generated directly by tracing the EVM opcodes from this contract.
///                     As a result, it may not compile or even be valid solidity code.
///                     Despite this, it should be obvious what each function does. Overall
///                     logic should have been preserved throughout decompiling.
///
/// @custom:github    You can find the open-source decompiler here:
///                       https://heimdall.rs

contract DecompiledContract {
    address public owner;
    mapping(bytes32 => bytes32) storage_map_r;
    uint256 public minEntryInWei;
    uint256 public gameRunCounter;
    bytes32 store_o;
    bytes32 store_j;
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_n;
    uint256 public minEntriesRequiredPerGame;
    uint256 public getNumberOfBets;
    uint256 public potSize;
    uint256 store_h;
    bytes32 store_i;
    bytes32 store_q;
    bytes32 store_l;
    mapping(bytes32 => bytes32) storage_map_m;
    mapping(bytes32 => bytes32) storage_map_k;
    bool public _onlyAdmin_ToggleGame;
    
    event betAccepted(address, uint256, uint256);
    event betPlaced(address, uint256, uint256);
    event startWinnerDraw(uint256, address, uint256, uint256);
    event successDrawWinner(bool);
    event rollbackWithDraw(address, uint256);
    event notReadyDrawWinner(bool);
    event amountWonByOwner(address, uint256);
    event betStarted(address, uint256);
    event showParticipants(address[]);
    event betNotPlaced(address, uint256, uint256);
    
    /// @custom:selector    0xc63db22f
    /// @custom:signature   _onlyAdmin_GetGameInformation() public view returns (bytes memory)
    function _onlyAdmin_GetGameInformation() public view returns (bytes memory) {
        require(address(msg.sender) == (address(owner / 0x01)));
        if (!getNumberOfBets) {
            var_d = 0x03;
            if ((0x20 + (0x20 + var_b)) + (0x20 * getNumberOfBets) > (0x20 + (0x20 + (0x20 + var_b)))) {
                emit showParticipants((0x20 + var_b) - var_b, getNumberOfBets);
                uint256 var_b = var_b + (0x20 + (0x20 * getNumberOfBets));
                if (!getNumberOfBets) {
                    var_d = 0x03;
                    if ((0x20 + var_b) + (0x20 * getNumberOfBets) > (0x20 + (0x20 + var_b))) {
                        if (!0 < (0x20 * var_b.length)) {
                            return abi.encodePacked((0x20 + var_b) - var_b, var_b.length);
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x542ee1e9
    /// @custom:signature   _onlyAdmin_SetMinEntriesRequiredPerGame(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function _onlyAdmin_SetMinEntriesRequiredPerGame(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(owner / 0x01)));
        minEntriesRequiredPerGame = arg0;
        return 0x01;
    }
    
    /// @custom:selector    0xf8d2971f
    /// @custom:signature   _onlyAdmin_setMinBetAmountInWei(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function _onlyAdmin_setMinBetAmountInWei(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(owner / 0x01)));
        minEntryInWei = arg0;
        return 0x01;
    }
    
    /// @custom:selector    0xf90f4560
    /// @custom:signature   placeBet() public payable returns (bool)
    function placeBet() public payable returns (bool) {
        require(!(bytes1(_onlyAdmin_ToggleGame / 0x010000)) == 0x01);
        emit betNotPlaced(address(msg.sender), msg.value, block.number);
        require(!(bytes1(_onlyAdmin_ToggleGame / 0x0100)) == 0x01);
        require(getNumberOfBets < minEntriesRequiredPerGame);
        emit notReadyDrawWinner(0);
        return 0x01;
        require(!getNumberOfBets < minEntriesRequiredPerGame);
        store_h = block.number;
        uint256 var_d = 0x20 + (0x20 + (0x20 + var_d));
        require(var_d.length < 0x20);
        require(getNumberOfBets);
        require(((keccak256(var_g) / 0x01) % getNumberOfBets) < getNumberOfBets);
        var_h = 0x03;
        require(0x64);
        require(0x64);
        require(!(bytes1(store_j / 0x01)) == 0x01);
        emit startWinnerDraw((keccak256(var_g) / 0x01) % getNumberOfBets, address(storage_map_m[var_h] / 0x01), store_h, (potSize * store_l) / 0x64);
        address var_h = address(storage_map_k[var_h] / 0x01);
        storage_map_n[var_h] = (potSize * store_l) / 0x64;
        (bool success, bytes memory ret0) = address(owner / 0x01).transfer((potSize * store_o) / 0x64);
        emit amountWonByOwner(address(owner / 0x01), (potSize * store_o) / 0x64);
        if (!(_onlyAdmin_ToggleGame / 0x01) == 0x01) {
            var_h = address(storage_map_k[var_h] / 0x01);
            storage_map_n[var_h] = 0;
            (bool success, bytes memory ret0) = address(storage_map_k[var_h] / 0x01).transfer((potSize * store_l) / 0x64);
            var_h = address(storage_map_k[var_h] / 0x01);
            storage_map_n[var_h] = (potSize * store_l) / 0x64;
            emit rollbackWithDraw(address(storage_map_k[var_h] / 0x01), (potSize * store_l) / 0x64);
            store_i = 0;
            getNumberOfBets = 0;
            var_h = 0x03;
            if (!(keccak256(var_h) + getNumberOfBets) > keccak256(var_h)) {
                potSize = 0;
                emit successDrawWinner(0x01);
                gameRunCounter = gameRunCounter + store_q;
                return 0x01;
                emit startWinnerDraw((keccak256(var_g) / 0x01) % getNumberOfBets, address(storage_map_m[var_h] / 0x01), store_h, potSize);
                var_h = address(storage_map_k[var_h] / 0x01);
                storage_map_n[var_h] = potSize;
                if (!(_onlyAdmin_ToggleGame / 0x01) == 0x01) {
                    var_h = address(storage_map_k[var_h] / 0x01);
                    storage_map_n[var_h] = 0;
                    (bool success, bytes memory ret0) = address(storage_map_k[var_h] / 0x01).transfer(potSize);
                    return 0x01;
                    emit betStarted(address(msg.sender), msg.value);
                    if (!msg.value < minEntryInWei) {
                        var_d = 0x20 + (0x20 + (0x20 + var_d));
                        if (var_d.length < 0x20) {
                            store_i = uint256(keccak256(var_g));
                            emit betPlaced(address(msg.sender), msg.value, block.number);
                            store_h = block.number;
                            getNumberOfBets = getNumberOfBets + 0x01;
                            var_h = 0x03;
                            storage_map_r[var_h] = (address(msg.sender) * 0x01) | (uint96(storage_map_r[var_h]));
                            emit betAccepted(address(msg.sender), msg.value, block.number);
                            potSize = potSize + msg.value;
                            if (!(_onlyAdmin_ToggleGame / 0x0100) == 0x01) {
                                if (getNumberOfBets < minEntriesRequiredPerGame) {
                                    emit notReadyDrawWinner(0);
                                    return 0x01;
                                    if (!getNumberOfBets < minEntriesRequiredPerGame) {
                                        return 0x01;
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x4a8e9170
    /// @custom:signature   _onlyAdmin_Destroy() public
    function _onlyAdmin_Destroy() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        (bool success, bytes memory ret0) = address(owner / 0x01).transfer(potSize);
        selfdestruct(address(owner / 0x01));
    }
}