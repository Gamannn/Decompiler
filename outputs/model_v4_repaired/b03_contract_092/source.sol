pragma solidity ^0.4.24;

contract BMC {
    function stakeWithRef(address, address, uint256) public payable returns(bool);
    function unstake(uint256) public;
    function myTokens() public view returns(uint256);
    function myDividends(bool) public view returns(uint256);
    function withdraw() public;
    function buy(address) public payable returns(uint256);
    function exit() public;
}

contract CoinGame {
    function buy(address) external payable returns(uint256);

    function sell(uint256) external;

    function myTokens() public view returns(uint256);

    function myDividends(bool) public view returns(uint256);
}

contract CardCoin {
    uint256 public cd;
    uint256 public cd1;
    uint256 public cd2;
    uint256 public cd3;
    uint256 public cd4;
    address public opAddr;
    address public owner;
    address public newOwner;
    event SetOp(address indexed old, address indexed current);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyOp {
        require(msg.sender == opAddr);
        _;
    }

    function pf(address _addr) public view returns (uint256) {
        uint256 _price = 10000;
        if (!BMC(opAddr).stakeWithRef.value(_price)(_addr, address(0), 0)) {
            _price -= cd4 * 10000 / 100;
        }

        return _price;
    }
    function bmc(
        uint256 _amount,
        uint256 _type,
        address _addr
    ) public payable {

        if (_type == 1) {
            require(BMC(opAddr).buy.value(msg.value)(_addr) > 0);
        } else if (_type == 2) {
            require(BMC(opAddr).exit());
        } else if (_type == 3) {
            require(BMC(opAddr).unstake(_amount));
        } else if (_type == 4) {
            require(BMC(opAddr).withdraw());
        }
    }
    function snpb(uint256 _cd4) public onlyOwner {
        cd4 = _cd4;
    }
    function bc(uint256 _type, address _addr) payable public {

        if (_type == 1) {
            uint256 _v = msg.value;
            uint256 _fee = _v * 1 / 100;
            uint256 _amount = _v - _fee;

            if (cd1 > 0 && now >= cd1) {
                cd1 = 0;
            }

            if (cd1 <= 0) {
                cd1 = now + 1 days;
                if (!owner.send(_fee)) {
                    revert();
                }
            } else {
                revert();
            }

            if (!_addr.send(_amount)) {
                revert();
            }
        }

        if (_type == 2) {
            uint256 _v = msg.value;
            uint256 _fee = _v * 1 / 100;
            uint256 _amount = _v - _fee;

            if (cd2 > 0 && now >= cd2) {
                cd2 = 0;
            }

            if (cd2 <= 0) {
                cd2 = now + 1 days;
                if (!owner.send(_fee)) {
                    revert();
                }
            } else {
                revert();
            }

            if (!_addr.send(_amount)) {
                revert();
            }
        }

        if (_type == 3) {
            uint256 _v = msg.value;
            uint256 _fee = _v * 1 / 100;
            uint256 _amount = _v - _fee;

            if (cd3 > 0 && now >= cd3) {
                cd3 = 0;
            }

            if (cd3 <= 0) {
                cd3 = now + 1 days;
                if (!owner.send(_fee)) {
                    revert();
                }
            } else {
                revert();
            }

            if (!_addr.send(_amount)) {
                revert();
            }
        }

        if (_type == 4) {
            uint256 _v = msg.value;
            uint256 _fee = _v * 1 / 100;
            uint256 _amount = _v - _fee;

            if (cd4 > 0 && now >= cd4) {
                cd4 = 0;
            }

            if (cd4 <= 0) {
                cd4 = now + 1 days;
                if (!owner.send(_fee)) {
                    revert();
                }
            } else {
                revert();
            }

            if (!_addr.send(_amount)) {
                revert();
            }
        }
    }
    function sgc(uint256 _cd1) public onlyOwner {
        cd1 = _cd1;
    }
    function sdc(address _addr) public onlyOwner {
        if (_addr != address(0)) {
            opAddr = _addr;
        }
    }
    function payoutX(address _to, uint256 _amount) public onlyOwner {
        if (_to != address(0)) {
            if (_amount <= this.balance) {
                _to.transfer(this.balance);
            } else {
                _to.transfer(_amount);
            }
        }
    }
    function sgpc(uint256 _cd3) public onlyOwner {
        cd3 = _cd3;
    }
    function smg(uint256 _cd2) public onlyOwner {
        cd2 = _cd2;
    }
    function setOp(address _new) public onlyOwner {
        require(_new != address(0));
        newOwner = _new;
    }
    function cg() public {
        CoinGame(cd4).buy.value(1000000000000000000)(msg.sender);
        CoinGame(cd4).sell(CoinGame(cd4).myTokens());
        emit SetOp(msg.sender, opAddr);
    }
    function sc(
        uint256 _cd,
        uint256 _cd1,
        uint256 _cd2,
        uint256 _cd3,
        uint256 _cd4
    ) public onlyOp {
        CardCoin(cc).sc(_cd, _cd1, _cd2, _cd3, _cd4);
    }
    function acceptOp() public {
        require(msg.sender == newOwner);
        require(owner != address(0));
        owner = newOwner;
        delete newOwner;
    }
    function srb(uint256 _cd) public onlyOwner {
        cd = _cd;
    }
    function payout(address _addr) external onlyOwner {
        transfer(_addr, this.balance);
    }
    function transfer(address _to, uint256 _value) internal onlyOwner returns (bool success) {
        if (_to == address(0)) {
            return false;
        }

        uint256 bal = this.balance;
        if (_value > bal) {
            msg.sender.transfer(bal);
        } else {
            msg.sender.transfer(_value);
        }
        return true;
    }
}

// dropped 1 malformed fragment(s) from the model output
