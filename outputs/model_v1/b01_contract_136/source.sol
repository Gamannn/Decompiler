pragma solidity ^0.4.24;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Decompiled {
    using SafeMath for uint256;


    function setERC777(address _token) external onlyOwner {
        isERC777[_token] = true;
    }
    function isOwner(address _owner) public view returns(bool) {
        return _owner == owner;
    }
    function withdrawOverflow(address _token) external onlyOwner {
        withdraw(_token, address(this).balance.sub(balanceOf[_token][address(this)]));
    }
    function removeSpender(address _spender) external onlyOwner {
        isSpender[_spender] = false;
        emit Transfer(address(this), _spender, address(0), 0);
    }
    function unsetERC777(address _token) external onlyOwner {
        isERC777[_token] = false;
    }
    function tokenFallback(address _token, uint256 _value, bytes _data) public payable {
        transfer(_token, msg.sender, msg.sender, _value);
    }
    function approve(address _spender) external onlySpender {
        isApproved[msg.sender][_spender] = true;
        emit Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
    }
    function addSpender(address _spender) external onlyOwner {
        require(_spender != address(0));

        isSpender[_spender] = true;
        latestSpender = _spender;
        emit Transfer(address(this), _spender, _spender, 0);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function unapprove(address _spender) external {
        isApproved[msg.sender][_spender] = false;
        emit Approval(msg.sender, _spender, 0);
    }
}

// dropped 5 malformed fragment(s) from the model output
