pragma solidity ^0.5.1;

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        require(c >= a);
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        return a - b;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a * b;
        require(a == 0 || c / a == b);
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {
        return a / b;
    }
}

interface ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes calldata data) external;
}

interface IOracle {
    function getDataFeedValue(bytes32 feedId) external view returns (uint256 value);
}

contract PEG {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    string public symbol;
    string public  name;
    uint8 public decimals;
    uint _totalSupply;
    uint256 constant private MAX_UINT256 = 2**256 - 1;
    uint256 constant private MIN_TIME_BETWEEN_PRICE_ADJUSTMENTS = 1 days;
    uint256 constant private MIN_ETH_POOL_SIZE = 1 ether;
    uint256 constant private MIN_PEG_SUPPLY = 1000000000000000000000000000;
    uint256 constant private MAX_PEG_SUPPLY = 2000000000000000000000000000;
    uint256 constant private INITIAL_PEG_SUPPLY = 1000000000000000000000000000;
    uint256 constant private INITIAL_ETH_POOL_SIZE = 100 ether;
    uint256 constant private INITIAL_PEG_TO_ETH_RATIO = 1000000000000000000000000000;
    uint256 constant private PRICE_ADJUSTMENT_INCREMENT = 1000000000000000000000000000;
    uint256 constant private PRICE_ADJUSTMENT_DENOMINATOR = 1000000000000000000000000000;
    uint256 constant private INFLATE_RATE = 1000000000000000000000000000;
    uint256 constant private DEPRECATE_RATE = 1000000000000000000000000000;
    uint256 constant private MIN_INFLATE_AMOUNT = 100000000000000000000000000;
    uint256 constant private MIN_DEPRECATE_AMOUNT = 100000000000000000000000000;
    uint256 constant private MIN_DUMP_CONTRACT_CODE_LENGTH = 100;
    uint256 constant private MIN_DUMP_CONTRACT_BALANCE = 1 ether;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION = 1000000000000000000000000000;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION_DECAY = 1000000000000000000000000000;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION_DECAY_INTERVAL = 1 hours;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION_DECAY_INTERVAL_DECAY = 1000000000000000000000000000;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION_DECAY_INTERVAL_DECAY_INTERVAL = 1 hours;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION_DECAY_INTERVAL_DECAY_INTERVAL_DECAY = 1000000000000000000000000000;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL = 1 hours;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY = 1000000000000000000000000000;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL = 1 hours;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY = 1000000000000000000000000000;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL = 1 hours;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY = 1000000000000000000000000000;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL = 1 hours;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY = 1000000000000000000000000000;
    uint256 constant private MIN_DUMP_CONTRACT_CALLER_REPUTATION_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL_DECAY_INTERVAL = 1 hours;

    function () external payable {
        mintTokens(msg.value);
    }
    function mintTokens(uint256 _value) internal returns (uint256) {
        uint256 ethBalance = address(this).balance.sub(_value);

        uint256 pegToEthRatio = getPegToEthRatio().mul(ethBalance).div(MAX_UINT256);

        balances[address(this)] = balances[address(this)].sub(pegToEthRatio);
        balances[msg.sender] = balances[msg.sender].add(pegToEthRatio);

        emit MintEvent(msg.sender, pegToEthRatio);
        emit Transfer(address(this), msg.sender, pegToEthRatio);

        if (now < (_totalSupply.add(_value)) + MIN_TIME_BETWEEN_PRICE_ADJUSTMENTS) {
            updatePegToEthRatio();
        }

        return pegToEthRatio;
    }
    function getPegToEthRatio() internal view returns (uint256) {
        return _totalSupply.mul(INITIAL_PEG_TO_ETH_RATIO).div(getTotalPoolValue());
    }
    function getTotalPoolValue() internal view returns (uint256) {
        return getPEG().mul(getETHUSDPrice()).div(1 ether);
    }
    function updatePegToEthRatio() internal returns (uint256) {
        uint256 ethPoolSize = getETHPoolSize();

        if (ethPoolSize > MIN_ETH_POOL_SIZE && _totalSupply < MAX_PEG_SUPPLY) {
            increasePegSupply(ethPoolSize);
        } else if (ethPoolSize <= MIN_ETH_POOL_SIZE && _totalSupply > MIN_PEG_SUPPLY) {
            decreasePegSupply(ethPoolSize);
        }

        return getPegToEthRatio();
    }
    function getETHUSDPrice() internal view returns (uint256) {
        return getPriceETH_USD();
    }
    function getETHPoolSize() internal view returns (uint256) {
        return address(this).balance;
    }
    function increasePegSupply(uint256 _amount) internal returns (uint256) {
        if (_amount < MIN_INFLATE_AMOUNT) { return 0; }

        uint256 pegIncrease = _amount.mul(INFLATE_RATE).div(1 ether);

        _mint(owner, pegIncrease);

        return pegIncrease;
    }
    function decreasePegSupply(uint256 _amount) internal returns (uint256) {
        if (_amount < MIN_DEPRECATE_AMOUNT) { return 0; }

        uint256 pegDecrease = _amount.mul(DEPRECATE_RATE).div(1 ether);

        _burn(owner, pegDecrease);

        return pegDecrease;
    }
    function _mint(address account, uint256 value) internal {
        require(account != address(0));
        _totalSupply = _totalSupply.add(value);
        balances[account] = balances[account].add(value);
        emit Transfer(address(0), account, value);
    }
    function _burn(address account, uint256 value) internal {
        require(account != address(0));
        require(value <= balances[account]);
        _totalSupply = _totalSupply.sub(value);
        balances[account] = balances[account].sub(value);
        emit Transfer(account, address(0), value);
    }
    function approve(address spender, uint tokens) public returns (bool success) {
        allowed[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        return true;
    }
    function getPEG()
        external
        payable
        returns (bool success, uint amount)
    {
        uint ethValue = msg.value.mul(1 ether).div(address(this).balance);

        balances[address(this)] = balances[address(this)].sub(ethValue);
        balances[msg.sender] = balances[msg.sender].add(ethValue);

        emit LogGetPEG(msg.sender, ethValue);
        emit Transfer(address(this), msg.sender, ethValue);

        if(now < _totalSupply + MIN_TIME_BETWEEN_PRICE_ADJUSTMENTS){
            return (true, adjustPrice());
        } else {
            return (true, ethValue);
        }
    }
    function adjustPrice() private returns (uint){

        uint pegToEthRatio = getPegToEthRatio();

        if(pegToEthRatio > INITIAL_PEG_TO_ETH_RATIO.add(PRICE_ADJUSTMENT_INCREMENT)){
            uint increaseAmount = MIN_INFLATE_AMOUNT.mul(INFLATE_RATE).div(pegToEthRatio.sub(INITIAL_PEG_TO_ETH_RATIO));
            mint(increaseAmount);
            return increaseAmount;
        } else if(pegToEthRatio < INITIAL_PEG_TO_ETH_RATIO.sub(PRICE_ADJUSTMENT_INCREMENT)){
            uint decreaseAmount = MIN_DEPRECATE_AMOUNT.mul(DEPRECATE_RATE).div(INITIAL_PEG_TO_ETH_RATIO.sub(pegToEthRatio));
            burn(decreaseAmount);
            return decreaseAmount;
        } else {
            return 0;
        }
    }
    function mint(uint _amount) private returns (bool) {
        _mint(_msgSender(), _amount);
        return true;
    }
    function burn(uint _value) public returns (bool) {
        _burn(_msgSender(), _value);
        return true;
    }
    function _msgSender() internal view returns (address payable) {
        return msg.sender;
    }
    function dumpContractCode() external view returns (bytes memory o_code) {
        assembly {
            let size := extcodesize(address)
            let ptr := mload(0x40)
            mstore(ptr, size)
            mstore(add(ptr, 0x20), extcodecopy(address, 0, 0, size))
            o_code := mload(0x40)
        }
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function getNextPriceAdjustmentTime() public view returns (uint256) {
    	if (now >= _nextPriceAdjustmentTime + MIN_TIME_BETWEEN_PRICE_ADJUSTMENTS) {
    		return 0;
    	}

    	return _nextPriceAdjustmentTime + MIN_TIME_BETWEEN_PRICE_ADJUSTMENTS - now;
    }
    function getPoolBalances() public view returns (uint256 ethPoolBalance, uint256 pegPoolBalance) {
        ethPoolBalance = address(this).balance;
        pegPoolBalance = balanceOf(address(this));
    }
    function balanceOf(address tokenOwner) public view returns (uint balance) {
        return balances[tokenOwner];
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
    	require(_to != address(0));
    	if (_to == address(this)) {
    		return burn(_value);
    	} else {
    		balances[msg.sender] = balances[msg.sender].sub(_value);
    		balances[_to] = balances[_to].add(_value);
    		emit Transfer(msg.sender, _to, _value);
    		return true;
    	}
    }
    function inflateEtherPool() public returns (bool success) {
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes memory _extraData) public returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);

        if (_value > 2 ** 256 - 1) revert();
        if (_extraData.length > 0 && !_isContract(spender)) revert();

        _approve(msg.sender, _spender, _value);

        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, _value, address(this), _extraData);

        return true;
    }
    function _approve(address _owner, address _spender, uint256 _value) internal {
        balances[_owner][_spender] = _value;
        emit Approval(_owner, _spender, _value);
    }
    function _isContract(address addr) internal view returns (bool) {
        uint256 length;

        assembly {length := extcodesize(addr)}
        return length > 0;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public returns (bool success) {
        require(msg.sender == owner);
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function getPriceETH_USD() public view returns (uint256 price, bool success) {
        bytes32 feedId = bytes32(
            uint256(keccak256("price.oracle.eth.usd"))
        );
        try IOracle(this).getDataFeedValue(feedId) returns (uint256 _price) {
            price = _price;
            success = true;
        } catch {
            price = 0;
            success = false;
        }
    }
    function getEther(uint256 pegAmount) public returns (bool success, uint256 ethReceived) {
    	ethReceived = balanceOf(address(this)).add(msg.value.mul(pegAmount).div(INITIAL_PEG_TO_ETH_RATIO));
    	uint256 fee = ethReceived.div(10);

    	balances[address(this)] = balances[address(this)].sub(pegAmount);
    	balances[msg.sender] = balances[msg.sender].sub(pegAmount);

    	emit Transfer(msg.sender, address(this), pegAmount);
    	emit Transfer(address(this), msg.sender, pegAmount);

    	msg.sender.transfer(fee);

    	if(now < (_totalSupply + _totalSupply) + MIN_TIME_BETWEEN_PRICE_ADJUSTMENTS){
    		return getPEG();
    	}else{
    		return (true, ethReceived);
    	}
    }
    function transferOwnership(address _newOwner) public {
        require(msg.sender == owner);
        newOwner = _newOwner;
    }
}

