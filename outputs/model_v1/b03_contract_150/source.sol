pragma solidity ^0.4.24;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Decompiled {
    using SafeMath for uint256;


    function () payable public {}
    function name() public view returns (string) {
        return _name;
    }
    function approve(address _spender, uint256 _amount) public whenNotPaused validAddress(_spender) returns (bool success) {
        _allowed[msg.sender][_spender] = _amount;
        emit Approval(msg.sender, _spender, _amount);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function decimals() public view returns (uint8) {
        return _decimals;
    }
    function increaseAllowance(address _spender, uint256 _addedValue) public returns (bool) {
        require(_paused == false);
        require(_spender != address(0));

        _allowed[msg.sender][_spender] = _allowed[msg.sender][_spender].add(_addedValue);

        emit Approval(msg.sender, _spender, _allowed[msg.sender][_spender]);
        return true;
    }
    function withdrawEther(uint256 _amount) external onlyOwner {
        msg.sender.transfer(_amount);
    }
    function unpause() external onlyOwner whenPaused {
        _paused = false;
        emit Unpause();
    }
    function paused() public view returns (bool) {
        return _paused;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return _balances[_owner];
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipTransferred(_owner, address(0));
        _owner = address(0);
    }
    function pause() public onlyOwner whenNotPaused {
        _paused = true;
        emit Pause();
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function isOwner() public view returns(bool) {
        return msg.sender == _owner;
    }
    function symbol() public view returns (string) {
        return _symbol;
    }
    function decreaseAllowance(
        address _spender,
        uint256 _subtractedValue
    )
        public
        whenNotPaused
        validAddress(_spender)
        returns (bool)
    {
        _allowed[msg.sender][_spender] = _allowed[msg.sender][_spender].sub(_subtractedValue);
        emit Approval(msg.sender, _spender, _allowed[msg.sender][_spender]);
        return true;
    }
    function transfer(address _to, uint256 _amount) external whenNotPaused validAddress(_to) returns (bool) {
        _transfer(msg.sender, _to, _amount);
        return true;
    }
    function allowance(address owner, address spender) public view returns (uint256) {
        return _allowed[owner][spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(_owner, newOwner);
        _owner = newOwner;
    }
}

// dropped 2 malformed fragment(s) from the model output
